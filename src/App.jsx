
import React, { useEffect, useState } from 'react';
import ItemForm from './components/ItemForm';
import ItemList from './components/ItemList';

function App() {
  const [items, setItems] = useState([]);

  const handleAdd = (newItem) => {
    setItems((previousItems) => [...previousItems, newItem]);
  };

  return (
    <main className="app-shell">
      <header className="app-header">
        <div>
          <p className="eyebrow">Personal maintenance</p>
          <h1>Fix it later</h1>
        </div>
        <span className="item-count">{items.length} {items.length === 1 ? 'item' : 'items'}</span>
      </header>

      <section className="workspace">
        <ItemForm onAdd={handleAdd} />
        <ItemList items={items} />
      </section>
    </main>
  );
}

export default App;