"""HTTP smoke tests against explicitly supplied local container URLs (no Azure calls)."""
import json
import os
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def call(base, path, method='GET', payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    request = Request(base + path, data=data, method=method,
                      headers={'Content-Type': 'application/json'})
    try:
        response = urlopen(request, timeout=15)
    except HTTPError as error:
        response = error
    with response:
        body = response.read()
        return response.status, json.loads(body) if body else None


@unittest.skipUnless(os.getenv('FLASK_URL'), 'Set FLASK_URL to the local Flask container')
class FlaskHttpTests(unittest.TestCase):
    def test_routes_and_crud(self):
        base = os.environ['FLASK_URL']
        self.assertEqual(call(base, '/')[0], 200)
        self.assertEqual(call(base, '/health')[1]['status'], 'healthy')
        self.assertEqual(call(base, '/api/items', 'POST', [])[0], 400)
        status, item = call(base, '/api/items', 'POST', {'name': 'HTTP test'})
        self.assertEqual(status, 201)
        path = f"/api/items/{item['id']}"
        try:
            self.assertEqual(call(base, path)[1], item)
            self.assertIn(item, call(base, '/api/items')[1]['items'])
            self.assertEqual(call(base, path, 'PUT', {'name': ''})[0], 400)
            self.assertEqual(call(base, path, 'PUT', {'description': 'Updated'})[0], 200)
        finally:
            self.assertEqual(call(base, path, 'DELETE')[0], 204)
        self.assertEqual(call(base, path)[0], 404)


@unittest.skipUnless(os.getenv('PRODUCT_URL'), 'Set PRODUCT_URL to the local product container')
class ProductHttpTests(unittest.TestCase):
    def test_read_only_routes(self):
        base = os.environ['PRODUCT_URL']
        self.assertEqual(call(base, '/')[0], 200)
        self.assertEqual(call(base, '/health')[1]['status'], 'healthy')
        self.assertEqual(len(call(base, '/products')[1]), 5)
        self.assertEqual(call(base, '/products/1')[1]['name'], 'Laptop')
        self.assertEqual(call(base, '/products/999')[0], 404)
        self.assertEqual(call(base, '/products', 'POST', {})[0], 405)


@unittest.skipUnless(os.getenv('GATEWAY_URL'), 'Set GATEWAY_URL to the local gateway container')
class GatewayHttpTests(unittest.TestCase):
    def test_routes_and_backend_state(self):
        base = os.environ['GATEWAY_URL']
        self.assertEqual(call(base, '/')[0], 200)
        self.assertEqual(call(base, '/health')[1]['status'], 'healthy')
        self.assertEqual(call(base, '/api/products/bad%20id')[0], 400)
        if os.getenv('TEST_BACKEND_UNAVAILABLE') == '1':
            for path in ('/api/products', '/api/products/1'):
                self.assertEqual(call(base, path),
                                 (503, {'error': 'Product service unavailable'}))
        else:
            self.assertEqual(len(call(base, '/api/products')[1]), 5)
            self.assertEqual(call(base, '/api/products/1')[1]['price'], 999.99)
            self.assertEqual(call(base, '/api/products/999')[0], 404)


if __name__ == '__main__':
    unittest.main()
