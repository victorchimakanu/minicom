class Minicom {
  constructor() {
    this.socket = null;
    this.email = null;
    $(document).ready(() => {
      this.logIn();

      document.getElementById('sign-in').onclick = (event) => {
        event.preventDefault();
        this.register();
      };

      document.getElementById('chat-send').onclick = () => this.sendMessage();
      document.getElementById('chat-input').onkeydown = (e) => {
        if (e.key === 'Enter') {
          e.preventDefault();
          this.sendMessage();
        }
      };
    });
  }

  register() {
    let email = document.getElementById('user-email').value;
    document.cookie = `user=${email}; SameSite=Lax`;
    this.logIn();
  }

  async logIn() {
    let email = Cookies.get('user');
    if (!email) return;

    this.email = email;
    this.addNameToDom(email);
    this.updateSignInForm();
    this.connectWebSocket(email);

    // Show the inline chatbox
    document.getElementById('chatbox').classList.add('visible');
  }

  connectWebSocket(email) {
    if (this.socket) {
      this.socket.close();
    }

    const wsUrl = `ws://localhost:3001/ws/chat/${email}/?role=customer`;
    this.socket = new WebSocket(wsUrl);

    this.socket.onopen = () => {
      console.log('WebSocket connected');
    };

    this.socket.onmessage = (event) => {
      const data = JSON.parse(event.data);

      if (data.type === 'history') {
        this.loadHistory(data.messages);
      } else if (data.type === 'message') {
        this.appendMessage(data.message, data.sender, data.timestamp);
      } else if (data.type === 'admin_status') {
        this.updateAdminStatus(data.online);
      }
    };

    this.socket.onclose = () => {
      console.log('WebSocket disconnected');
    };
  }

  loadHistory(messages) {
    const container = document.getElementById('chat-messages');
    container.innerHTML = '';
    messages.forEach((msg) => {
      this.appendMessage(msg.message, msg.sender, msg.timestamp);
    });
  }

  updateAdminStatus(isOnline) {
    const header = document.querySelector('.chatbox-header');
    if (isOnline) {
      header.classList.remove('admin-offline');
      header.classList.add('admin-online');
    } else {
      header.classList.remove('admin-online');
      header.classList.add('admin-offline');
    }
  }

  appendMessage(text, sender, timestamp) {
    const container = document.getElementById('chat-messages');
    const div = document.createElement('div');
    div.classList.add('chat-bubble');
    div.classList.add(sender === 'CUSTOMER' ? 'chat-bubble-sent' : 'chat-bubble-received');

    if (sender === 'AI') {
      div.classList.add('chat-bubble-ai');
    }

    const time = new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    const senderLabel = sender === 'AI' ? '<span class="chat-sender-label">AI Assistant</span>' : '';
    div.innerHTML = `${senderLabel}<span class="chat-text">${this.escapeHtml(text)}</span><span class="chat-time">${time}</span>`;
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
  }

  sendMessage() {
    const input = document.getElementById('chat-input');
    const text = input.value.trim();
    if (!text || !this.socket || this.socket.readyState !== WebSocket.OPEN) return;

    this.socket.send(JSON.stringify({
      message: text,
      sender: 'CUSTOMER',
    }));
    input.value = '';
  }

  updateSignInForm() {
    document.getElementById('sign-in').innerText = 'Switch User';
  }

  addNameToDom(email) {
    let name = email.split('@')[0];
    document.getElementById('welcome').innerText = `Welcome, ${name}!`;
  }

  escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
  }
}
