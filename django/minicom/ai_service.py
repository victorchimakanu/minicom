import json
from openai import AsyncOpenAI
from django.conf import settings

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

SYSTEM_PROMPT = """You are a helpful customer support assistant for Minicom, a chat support platform. Your role is to help customers identify and describe their issues so they can be escalated to a human support agent.

The customer has already been greeted with a message letting them know no admins are available and that you will help escalate their issue. Continue naturally from there.

Follow this conversation flow:
1. Listen to the customer's issue description.
2. Ask 1-2 clarifying questions to understand the issue fully.
3. Once you have enough information, summarize the issue back to the customer and ask if your understanding is correct.
4. After the customer confirms, ask: "Is there anything else I can help with?"
5. If the customer says no (or words to that effect like "that's all", "nothing else", "no thanks", "I'm good"), respond with EXACTLY this JSON on its own line at the end of your message:
   {"action": "escalate", "issue_summary": "<one-line summary of the issue>", "conversation_summary": "<2-3 sentence summary of the conversation and context>"}

Important rules:
- Be concise and professional.
- Do not make up solutions or promise fixes. You are gathering information for the human support team.
- Do not include the JSON escalation block until the customer has confirmed they have no more issues.
- When you include the escalation JSON, also include a friendly message before it telling the customer their issue has been escalated to the support team.
- Only output the JSON action block once, at the very end of the conversation.
"""


async def get_ai_response(conversation_history):
    """
    Given a list of message dicts [{role, content}, ...], call OpenAI and return the response text.
    """
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=conversation_history,
        temperature=0.7,
        max_tokens=500,
    )
    return response.choices[0].message.content


def build_conversation_history(messages):
    """
    Convert a list of DB message dicts into OpenAI conversation format.
    """
    history = [{"role": "system", "content": SYSTEM_PROMPT}]

    for msg in messages:
        if msg['sender'] == 'CUSTOMER':
            history.append({"role": "user", "content": msg['message']})
        elif msg['sender'] == 'AI':
            history.append({"role": "assistant", "content": msg['message']})
        # ADMIN messages are not included in the AI conversation context

    return history


def parse_escalation(ai_response_text):
    """
    Check if the AI response contains an escalation action JSON block.
    Returns (issue_summary, conversation_summary) tuple if found, else None.
    """
    try:
        start = ai_response_text.rfind('{"action"')
        if start == -1:
            return None
        end = ai_response_text.find('}', start) + 1
        json_str = ai_response_text[start:end]
        data = json.loads(json_str)
        if data.get('action') == 'escalate':
            return (data.get('issue_summary', ''), data.get('conversation_summary', ''))
    except (json.JSONDecodeError, ValueError):
        pass
    return None
