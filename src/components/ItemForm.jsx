import React, { useState } from 'react';

function ItemForm({ onAdd }) {
  const [name, setName] = useState('');
  const [problem, setProblem] = useState('');
  const [priority, setPriority] = useState('Low');
  const [status, setStatus] = useState('Pending');

  function handleSubmit(e) {
    e.preventDefault();

    onAdd({
      item_name: name,
      problem: problem,
      priority: priority,
      status: status,
    });

    setName('');
    setProblem('');
    setPriority('Low');
    setStatus('Pending');
  }

  return (
    <form className="item-form" onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="Item Name"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />

      <input
        type="text"
        placeholder="Problem Description"
        value={problem}
        onChange={(e) => setProblem(e.target.value)}
      />

      <select value={priority} onChange={(e) => setPriority(e.target.value)}>
        <option value="Low">Low</option>
        <option value="Medium">Medium</option>
        <option value="High">High</option>
      </select>

      <select value={status} onChange={(e) => setStatus(e.target.value)}>
        <option value="Pending">Pending</option>
        <option value="Fixed">Fixed</option>
      </select>

      <button type="submit">Add Item</button>
    </form>
  );
}

export default ItemForm;
