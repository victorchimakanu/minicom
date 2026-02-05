import json
import re
from urllib.parse import unquote, parse_qs

from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async

from minicom.models import User, Message, Issue

# Module-level presence tracker: { group_name: set(channel_names) }
# Works because InMemoryChannelLayer = single Daphne process.
admin_connections = {}

BOT_GREETING = "\U0001f916 No admins are currently available, may I know what issues you have and I'll escalate for you"


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.email = unquote(self.scope['url_route']['kwargs']['email'])
        safe_email = re.sub(r'[^a-zA-Z0-9._-]', '_', self.email)
        self.group_name = f'chat_{safe_email}'

        # Determine role from query string
        query_string = self.scope.get('query_string', b'').decode('utf-8')
        params = parse_qs(query_string)
        self.role = params.get('role', ['customer'])[0]

        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

        # Track admin presence
        if self.role == 'admin':
            if self.group_name not in admin_connections:
                admin_connections[self.group_name] = set()
            admin_connections[self.group_name].add(self.channel_name)

            # Notify the group that admin is now online
            await self.channel_layer.group_send(
                self.group_name,
                {'type': 'admin_status', 'online': True}
            )

        # Send message history on connect
        messages = await self.get_message_history()
        await self.send(text_data=json.dumps({
            'type': 'history',
            'messages': messages,
        }))

        # Send current admin status to this connection
        await self.send(text_data=json.dumps({
            'type': 'admin_status',
            'online': self._is_admin_online(),
        }))

    async def disconnect(self, close_code):
        # Remove admin presence tracking
        if self.role == 'admin':
            if self.group_name in admin_connections:
                admin_connections[self.group_name].discard(self.channel_name)
                if not admin_connections[self.group_name]:
                    del admin_connections[self.group_name]

            # Notify group of updated admin status
            is_online = self._is_admin_online()
            await self.channel_layer.group_send(
                self.group_name,
                {'type': 'admin_status', 'online': is_online}
            )

            # If last admin left, send bot greeting
            if not is_online:
                await self._send_bot_greeting()

        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        message_text = data['message']
        sender = data['sender']  # 'ADMIN' or 'CUSTOMER'

        saved_message = await self.save_message(message_text, sender)

        await self.channel_layer.group_send(
            self.group_name,
            {
                'type': 'chat_message',
                'message': message_text,
                'sender': sender,
                'id': saved_message['id'],
                'timestamp': saved_message['timestamp'],
            }
        )

        # If sender is CUSTOMER and no admin is online, trigger AI response
        if sender == 'CUSTOMER' and not self._is_admin_online():
            await self.handle_ai_response()

    def _is_admin_online(self):
        """Check if any admin connection exists for this group."""
        return bool(admin_connections.get(self.group_name))

    async def _send_bot_greeting(self):
        """Send the bot greeting message when admin goes offline."""
        saved = await self.save_message(BOT_GREETING, 'AI')
        await self.channel_layer.group_send(
            self.group_name,
            {
                'type': 'chat_message',
                'message': BOT_GREETING,
                'sender': 'AI',
                'id': saved['id'],
                'timestamp': saved['timestamp'],
            }
        )

    async def handle_ai_response(self):
        """Generate and send AI response, handle escalation if triggered."""
        from minicom.ai_service import get_ai_response, build_conversation_history, parse_escalation

        messages = await self.get_message_history()
        conversation = build_conversation_history(messages)

        try:
            ai_text = await get_ai_response(conversation)
        except Exception:
            ai_text = "I'm sorry, I'm having trouble connecting right now. Please try again in a moment."

        # Check for escalation action
        escalation = parse_escalation(ai_text)

        # Clean the AI response text (remove the JSON block before sending to user)
        display_text = ai_text
        if escalation:
            json_start = ai_text.rfind('{"action"')
            if json_start > 0:
                display_text = ai_text[:json_start].strip()

        # Save and broadcast AI message
        saved = await self.save_message(display_text, 'AI')
        await self.channel_layer.group_send(
            self.group_name,
            {
                'type': 'chat_message',
                'message': display_text,
                'sender': 'AI',
                'id': saved['id'],
                'timestamp': saved['timestamp'],
            }
        )

        # Handle escalation
        if escalation:
            issue_summary, conversation_summary = escalation
            await self.create_issue(issue_summary, conversation_summary)

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'message',
            'message': event['message'],
            'sender': event['sender'],
            'id': event['id'],
            'timestamp': event['timestamp'],
        }))

    async def admin_status(self, event):
        """Send admin online/offline status to client."""
        await self.send(text_data=json.dumps({
            'type': 'admin_status',
            'online': event['online'],
        }))

    @database_sync_to_async
    def save_message(self, message_text, sender):
        user = User.get_or_create_from_email(self.email)
        msg = Message(to_user=user, message=message_text, sender=sender)
        msg.save()
        return {
            'id': msg.id,
            'timestamp': msg.timestamp.isoformat(),
        }

    @database_sync_to_async
    def get_message_history(self):
        user = User.get_or_create_from_email(self.email)
        messages = Message.objects.filter(to_user=user).order_by('timestamp')
        return [
            {
                'id': msg.id,
                'message': msg.message,
                'sender': msg.sender,
                'timestamp': msg.timestamp.isoformat(),
            }
            for msg in messages
        ]

    @database_sync_to_async
    def create_issue(self, issue_summary, conversation_summary):
        user = User.get_or_create_from_email(self.email)
        issue = Issue(
            user=user,
            issue_summary=issue_summary,
            conversation_summary=conversation_summary,
        )
        issue.save()
        return issue
