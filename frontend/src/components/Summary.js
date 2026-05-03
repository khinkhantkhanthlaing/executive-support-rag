import React from 'react';

function Summary({ summary }) {
  if (!summary) return null;
  return (
    <div style={{ background: '#f9f9f9', padding: 16, margin: '16px 0', borderRadius: 8 }}>
      <h3>Summary</h3>
      <p>{summary}</p>
    </div>
  );
}

export default Summary;
