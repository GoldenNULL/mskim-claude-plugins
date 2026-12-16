const test = require('node:test');
const assert = require('node:assert');
const { pageCount, pageSlice } = require('../src/pagination');

test('exact multiple', () => {
  assert.strictEqual(pageCount(10, 5), 2);
});

test('empty list', () => {
  assert.strictEqual(pageCount(0, 5), 0);
});

test('slice second page', () => {
  assert.deepStrictEqual(pageSlice([1, 2, 3, 4, 5, 6], 2, 5), [6]);
});
