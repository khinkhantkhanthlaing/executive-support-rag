import React, { useState } from 'react';
import axios from 'axios';

function Chat({ filters = {} }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;
    const userMsg = { sender: 'user', text: input };
    setMessages((msgs) => [...msgs, userMsg]);
    setInput('');
    setLoading(true);
    try {
      const res = await axios.post(
        '/rag/chat/',
        { query: input, filters },
        { baseURL: process.env.REACT_APP_API_URL || 'http://localhost:8000' }
      );
      console.log('Backend response:', res.data);
      setMessages((msgs) => [
        ...msgs,
        { sender: 'bot', text: (res.data.answer && res.data.answer.content) ? res.data.answer.content : (res.data.answer || 'No response from backend.') }
      ]);
    } catch (err) {
      setMessages((msgs) => [
        ...msgs,
        { sender: 'bot', text: 'Error contacting backend.' }
      ]);
    }
    setLoading(false);
  };

  return (
    <div style={{ maxWidth: 600, margin: '0 auto' }}>
      <div style={{ minHeight: 200, border: '1px solid #ccc', padding: 16, marginBottom: 8 }}>
        {messages.map((msg, idx) => (
          <div key={idx} style={{ textAlign: msg.sender === 'user' ? 'right' : 'left' }}>
            <b>{msg.sender === 'user' ? 'You' : 'SupportBot'}:</b> {msg.text}
          </div>
        ))}
        {loading && <div style={{ color: '#888' }}>SupportBot is typing...</div>}
      </div>
      <form onSubmit={sendMessage} style={{ display: 'flex' }}>
        <input
          value={input}
          onChange={e => setInput(e.target.value)}
          style={{ flex: 1, marginRight: 8 }}
          placeholder="Ask a question..."
          disabled={loading}
        />
        <button type="submit" disabled={loading}>Send</button>
      </form>
    </div>
  );
}

export default Chat;
