// Orders predate the shared helper and compute pages inline.
function listOrders(orders, page, perPage = 10) {
  const start = (page - 1) * perPage;
  return {
    items: orders.slice(start, start + perPage),
    pages: Math.floor(orders.length / perPage),
  };
}

module.exports = { listOrders };
