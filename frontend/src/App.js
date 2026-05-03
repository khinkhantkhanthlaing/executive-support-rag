
import React, { useState } from 'react';


import Chat from './components/Chat';
import Summary from './components/Summary';
import Filters from './components/Filters';
import Ingest from './components/Ingest';
import Retrieve from './components/Retrieve';


function App() {
  const [summary, setSummary] = useState('');
  const [filters, setFilters] = useState({ priority: '', customer_tier: '' });

  return (
    <div style={{ padding: 32 }}>
      <h1>Executive Customer Support RAG System</h1>
      <p>Chat system for support managers, CX leads, and executives.</p>
      <Filters filters={filters} setFilters={setFilters} />
      <Ingest />
      <Retrieve filters={filters} />
      <Summary summary={summary} />
      <Chat filters={filters} />
    </div>
  );
}

export default App;
