import React, { useState } from 'react';
import axios from 'axios';

function Retrieve({ filters }) {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleRetrieve = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResults([]);
    try {
      const res = await axios.post(
        '/rag/chat/',
        { query, filters },
        { baseURL: process.env.REACT_APP_API_URL || 'http://localhost:8000' }
      );
      setResults(res.data.context || []);
    } catch (err) {
      setResults(['Error retrieving data.']);
    }
    setLoading(false);
  };

  return (
    <form onSubmit={handleRetrieve} style={{ margin: '24px 0', padding: 16, border: '1px solid #eee', borderRadius: 8 }}>
      <h3>Retrieve Documents</h3>
      <input
        value={query}
        onChange={e => setQuery(e.target.value)}
        placeholder="Enter retrieval query..."
        style={{ width: '60%', marginRight: 8 }}
        required
      />
      <button type="submit" disabled={loading}>{loading ? 'Retrieving...' : 'Retrieve'}</button>
      <div style={{ marginTop: 12 }}>
        {results.map((r, i) => (
          <div key={i} style={{ background: '#f6f6f6', margin: '4px 0', padding: 8, borderRadius: 4 }}>{typeof r === 'string' ? r : r}</div>
        ))}
      </div>
    </form>
  );
}

export default Retrieve;
