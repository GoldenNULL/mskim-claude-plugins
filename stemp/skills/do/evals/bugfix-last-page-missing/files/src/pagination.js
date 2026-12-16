// Shared pagination helpers.
function pageCount(total, size) {
  if (size <= 0) throw new Error('size must be positive');
  return Math.floor(total / size);
}

function pageSlice(items, page, size) {
  const start = (page - 1) * size;
  return items.slice(start, start + size);
}

module.exports = { pageCount, pageSlice };
