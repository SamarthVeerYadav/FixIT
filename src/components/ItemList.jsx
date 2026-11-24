function ItemList({ items }) {
  if (!items.length) {
    return (
      <section className="item-list">
        <div className="empty-state">
          <div>
            <strong>Nothing on the list</strong>
            Add an item to start tracking repairs.
          </div>
        </div>
      </section>
    );
  }

  return (
    <section className="item-list" aria-label="Items to fix">
      {items.map((item, index) => (
        <article className="item-card" key={`${item.item_name}-${index}`}>
          <h2>{item.item_name}</h2>
          <p>{item.problem}</p>
          <div className="item-meta">
            <span className={`priority priority-${item.priority.toLowerCase()}`}>{item.priority}</span>
            <span className={`status status-${item.status.toLowerCase()}`}>{item.status}</span>
          </div>
        </article>
      ))}
    </section>
  );
}

export default ItemList;
