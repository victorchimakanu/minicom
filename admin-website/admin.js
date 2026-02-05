class AdminApp {
  constructor() {
    this.userEndpoint = 'http://localhost:3001/admin_api/users';
    this.issuesEndpoint = 'http://localhost:3001/admin_api/issues';
    this.selectedUserId = null;
    this.selectedUserEmail = null;
    this.socket = null;
    $(document).ready(() => {
      this.loadUsers();
      this.loadIssues();
      setInterval(() => this.loadIssues(), 30000);

      document.getElementById('chat-send').onclick = () => this.sendMessage();
      document.getElementById('chat-input').onkeydown = (e) => {
        if (e.key === 'Enter') {
          e.preventDefault();
          this.sendMessage();
        }
      };
    });
  }

  setReceiver(context) {
    let dataAttributes = context.dataset;
    this.selectedUserEmail = dataAttributes.userEmail;
    this.selectedUserId = dataAttributes.userId;

    // Highlight selected user
    document.querySelectorAll('#user-list .list-group-item').forEach((li) => {
      li.classList.remove('selected');
    });
    context.classList.add('selected');

    // Show chat panel, hide placeholder
    document.getElementById('chat-user-label').textContent = dataAttributes.userEmail;
    document.getElementById('chat-panel-placeholder').style.display = 'none';
    document.getElementById('chat-panel-active').classList.add('visible');

    this.connectWebSocket(dataAttributes.userEmail);
  }

  connectWebSocket(email) {
    if (this.socket) {
      this.socket.close();
    }

    const wsUrl = `ws://localhost:3001/ws/chat/${email}/?role=admin`;
    this.socket = new WebSocket(wsUrl);

    this.socket.onopen = () => {
      console.log('Admin WebSocket connected for', email);
    };

    this.socket.onmessage = (event) => {
      const data = JSON.parse(event.data);

      if (data.type === 'history') {
        this.loadHistory(data.messages);
      } else if (data.type === 'message') {
        this.appendMessage(data.message, data.sender, data.timestamp);
      }
    };

    this.socket.onclose = () => {
      console.log('Admin WebSocket disconnected');
    };
  }

  loadHistory(messages) {
    const container = document.getElementById('chat-messages');
    container.innerHTML = '';
    messages.forEach((msg) => {
      this.appendMessage(msg.message, msg.sender, msg.timestamp);
    });
  }

  appendMessage(text, sender, timestamp) {
    const container = document.getElementById('chat-messages');
    const div = document.createElement('div');
    div.classList.add('chat-bubble');

    if (sender === 'ADMIN') {
      div.classList.add('chat-bubble-sent');
    } else if (sender === 'AI') {
      div.classList.add('chat-bubble-received', 'chat-bubble-ai');
    } else {
      div.classList.add('chat-bubble-received');
    }

    const time = new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    const senderLabel = sender === 'AI' ? '<span class="chat-sender-label">AI Assistant</span>'
                      : sender === 'CUSTOMER' ? '<span class="chat-sender-label">Customer</span>'
                      : '';
    div.innerHTML = `${senderLabel}<span class="chat-text">${this.escapeHtml(text)}</span><span class="chat-time">${time}</span>`;
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
  }

  loadUsers() {
    $.get(this.userEndpoint).done((users) => {
      users.forEach((user) => this.addUserToList(user));
    });
  }

  addUserToList(user) {
    let userList = document.getElementById('user-list');
    let listItem = document.createElement('li');
    let userEmail = document.createTextNode(user.email);

    listItem.setAttribute('data-user-id', user.id);
    listItem.setAttribute('data-user-email', user.email);
    listItem.classList.add('list-group-item');
    listItem.onclick = () => this.setReceiver(listItem);

    listItem.appendChild(userEmail);
    userList.appendChild(listItem);
  }

  loadIssues() {
    $.get(this.issuesEndpoint).done((issues) => {
      const container = document.getElementById('issues-list');
      if (!issues || issues.length === 0) {
        container.innerHTML = '<p class="issues-placeholder">No escalated issues.</p>';
        return;
      }
      container.innerHTML = '';
      issues.forEach((issue) => this.addIssueCard(issue, container));
    });
  }

  addIssueCard(issue, container) {
    const card = document.createElement('div');
    card.classList.add('issue-card');

    const statusClass = issue.status === 'OPEN' ? 'status-open'
                      : issue.status === 'IN_PROGRESS' ? 'status-in-progress'
                      : 'status-resolved';

    const time = new Date(issue.created_at).toLocaleDateString([], {
      month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit'
    });

    card.innerHTML = `
      <div class="issue-card-header">
        <span class="issue-user">${this.escapeHtml(issue.user_email)}</span>
        <span class="issue-status ${statusClass}">${issue.status}</span>
      </div>
      <div class="issue-summary">${this.escapeHtml(issue.issue_summary)}</div>
      <div class="issue-conversation-summary">${this.escapeHtml(issue.conversation_summary)}</div>
      <div class="issue-time">${time}</div>
    `;

    container.appendChild(card);
  }

  sendMessage() {
    const input = document.getElementById('chat-input');
    const text = input.value.trim();
    if (!text || !this.socket || this.socket.readyState !== WebSocket.OPEN) return;

    this.socket.send(JSON.stringify({
      message: text,
      sender: 'ADMIN',
    }));
    input.value = '';
  }

  escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
  }
}
