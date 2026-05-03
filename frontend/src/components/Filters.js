import React from 'react';

function Filters({ filters, setFilters }) {
  return (
    <div style={{ margin: '16px 0' }}>
      <label>
        Priority:
        <select value={filters.priority} onChange={e => setFilters(f => ({ ...f, priority: e.target.value }))}>
          <option value="">All</option>
          <option value="P1">P1</option>
          <option value="P2">P2</option>
          <option value="P3">P3</option>
        </select>
      </label>
      <label style={{ marginLeft: 16 }}>
        Customer Tier:
        <select value={filters.customer_tier} onChange={e => setFilters(f => ({ ...f, customer_tier: e.target.value }))}>
          <option value="">All</option>
          <option value="Enterprise">Enterprise</option>
          <option value="Business">Business</option>
          <option value="Individual">Individual</option>
        </select>
      </label>
    </div>
  );
}

export default Filters;
