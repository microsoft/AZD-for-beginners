const { test } = require('node:test');
const assert = require('node:assert/strict');
const http = require('node:http');
const { once } = require('node:events');

test('gateway forwards products and handles invalid requests and backend failures', async (t) => {
  let mode = 'ok';
  const backend = http.createServer((req, res) => {
    if (mode === 'timeout') return;
    if (mode === 'disconnect') return req.socket.destroy();
    res.setHeader('content-type', 'application/json');
    if (mode === 'error') {
      res.writeHead(500).end('{"internal":"private-details"}');
    } else if (req.url === '/products') {
      res.end('[{"id":1,"name":"Laptop"}]');
    } else if (req.url === '/products/1') {
      res.end('{"id":1,"name":"Laptop"}');
    } else {
      res.writeHead(404).end('{"error":"Not found"}');
    }
  });
  backend.listen(0, '127.0.0.1');
  await once(backend, 'listening');
  process.env.PRODUCT_SERVICE_URL = `http://127.0.0.1:${backend.address().port}`;
  delete process.env.APPLICATIONINSIGHTS_CONNECTION_STRING;
  const app = require('./app');
  const gateway = app.listen(0, '127.0.0.1');
  await once(gateway, 'listening');
  t.after(() => {
    backend.closeAllConnections();
    backend.close();
    gateway.closeAllConnections();
    gateway.close();
  });
  const base = `http://127.0.0.1:${gateway.address().port}`;

  await t.test('root, health, list and detail', async () => {
    assert.equal((await (await fetch(base)).json()).service, 'API Gateway');
    assert.equal((await fetch(`${base}/health`)).status, 200);
    assert.deepEqual(await (await fetch(`${base}/api/products`)).json(),
      [{ id: 1, name: 'Laptop' }]);
    assert.equal((await (await fetch(`${base}/api/products/1`)).json()).id, 1);
  });
  await t.test('not-found and invalid IDs', async () => {
    assert.equal((await fetch(`${base}/api/products/999`)).status, 404);
    assert.equal((await fetch(`${base}/api/products/bad%20id`)).status, 400);
    const invalidPath = await fetch(`${base}/api/products/%zz`);
    assert.equal(invalidPath.status, 400);
    assert.deepEqual(await invalidPath.json(), { error: 'Invalid request path' });
    const missing = await fetch(`${base}/missing`);
    assert.equal(missing.status, 404);
    assert.deepEqual(await missing.json(), { error: 'Endpoint not found' });
  });
  await t.test('malformed and oversized JSON preserve client error status', async () => {
    const options = { method: 'POST', headers: { 'content-type': 'application/json' } };
    const malformed = await fetch(`${base}/api/products`, { ...options, body: '{' });
    assert.equal(malformed.status, 400);
    assert.deepEqual(await malformed.json(), { error: 'Request must be valid JSON' });
    const oversized = await fetch(`${base}/api/products`,
      { ...options, body: JSON.stringify({ value: 'a'.repeat(110000) }) });
    assert.equal(oversized.status, 413);
  });
  for (const failure of ['error', 'disconnect', 'timeout']) {
    await t.test(`${failure} returns sanitized 503`, async () => {
      mode = failure;
      for (const path of ['/api/products', '/api/products/1']) {
        const response = await fetch(`${base}${path}`);
        assert.equal(response.status, 503);
        assert.deepEqual(await response.json(), { error: 'Product service unavailable' });
      }
      assert.equal((await fetch(`${base}/health`)).status, 200);
    });
  }
});
