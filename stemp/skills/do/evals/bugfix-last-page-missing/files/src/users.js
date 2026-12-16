const { pageCount, pageSlice } = require('./pagination');

function listUsers(users, page, size = 5) {
  return {
    items: pageSlice(users, page, size),
    pages: pageCount(users.length, size),
  };
}

module.exports = { listUsers };
