import React, { useState } from 'react';
import axios from 'axios';

function Ingest({ onIngested }) {
  const [text, setText] = useState('');
  const [metadata, setMetadata] = useState({ priority: '', customer_tier: '', category: '' });
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage('');
    try {
      await axios.post(
        '/rag/ingest/',
        { text, metadata },
        { baseURL: process.env.REACT_APP_API_URL || 'http://localhost:8000' }
      );
      setMessage('Document ingested!');
      setText('');
      setMetadata({ priority: '', customer_tier: '', category: '' });
      if (onIngested) onIngested();
    } catch (err) {
      setMessage('Error ingesting document.');
    }
    setLoading(false);
  };

  return (
    <form onSubmit={handleSubmit} style={{ margin: '24px 0', padding: 16, border: '1px solid #eee', borderRadius: 8 }}>
      <h3>Ingest Document</h3>
      <textarea
        value={text}
        onChange={e => setText(e.target.value)}
        placeholder="Paste document or incident report here..."
        rows={4}
        style={{ width: '100%', marginBottom: 8 }}
        required
      />
      <div style={{ display: 'flex', gap: 8, marginBottom: 8 }}>
        <select value={metadata.priority} onChange={e => setMetadata(m => ({ ...m, priority: e.target.value }))} required>
          <option value="">Priority</option>
          <option value="P1">P1</option>
          <option value="P2">P2</option>
          <option value="P3">P3</option>
        </select>
        <select value={metadata.customer_tier} onChange={e => setMetadata(m => ({ ...m, customer_tier: e.target.value }))} required>
          <option value="">Customer Tier</option>
          <option value="Enterprise">Enterprise</option>
          <option value="Business">Business</option>
          <option value="Individual">Individual</option>
        </select>
        <input
          value={metadata.category}
          onChange={e => setMetadata(m => ({ ...m, category: e.target.value }))}
          placeholder="Category"
          required
        />
      </div>
      <button type="submit" disabled={loading}>{loading ? 'Ingesting...' : 'Ingest'}</button>
      {message && <div style={{ marginTop: 8 }}>{message}</div>}
    </form>
  );
}

export default Ingest;
