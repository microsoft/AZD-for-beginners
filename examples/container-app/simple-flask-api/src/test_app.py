import unittest

import app


class ItemApiTests(unittest.TestCase):
    def setUp(self):
        app.items.clear()
        app.item_counter = 0
        self.client = app.app.test_client()

    def test_crud(self):
        created = self.client.post('/api/items', json={'name': 'Notebook'})
        self.assertEqual(created.status_code, 201)
        item_id = created.json['id']
        path = f'/api/items/{item_id}'
        self.assertEqual(self.client.get(path).json, created.json)
        self.assertEqual(self.client.get('/api/items').json['total'], 1)
        updated = self.client.put(path, json={'description': 'Ruled pages'})
        self.assertEqual(updated.status_code, 200)
        self.assertEqual(updated.json['name'], 'Notebook')
        self.assertEqual(updated.json['description'], 'Ruled pages')
        self.assertIn('updated_at', updated.json)
        self.assertEqual(self.client.delete(path).status_code, 204)
        for method in ('get', 'put', 'delete'):
            self.assertEqual(getattr(self.client, method)(path).status_code, 404)

    def test_invalid_create_does_not_mutate_store(self):
        for payload in (None, [], 'text', {}, {'name': 7}, {'name': '  '},
                        {'name': 'Valid', 'description': []}):
            with self.subTest(payload=payload):
                response = self.client.post('/api/items', json=payload)
                self.assertEqual(response.status_code, 400)
                self.assertIn('error', response.json)
        self.assertEqual(self.client.get('/api/items').json['total'], 0)
        self.assertEqual(app.item_counter, 0)

    def test_invalid_update_preserves_item(self):
        original = self.client.post('/api/items', json={'name': 'Original'}).json
        for payload in ([], {'name': None}, {'name': ''}, {'description': None}):
            with self.subTest(payload=payload):
                self.assertEqual(self.client.put('/api/items/1', json=payload).status_code, 400)
                self.assertEqual(self.client.get('/api/items/1').json, original)

    def test_malformed_json(self):
        self.assertEqual(self.client.post('/api/items', data='{',
                                         content_type='application/json').status_code, 400)

    def test_health_and_missing_route(self):
        self.assertEqual(self.client.get('/').json['service'], 'simple-flask-api')
        health = self.client.get('/health')
        self.assertEqual(health.status_code, 200)
        self.assertTrue(health.json['timestamp'].endswith('+00:00'))
        self.assertEqual(self.client.get('/missing').json, {'error': 'Endpoint not found'})


if __name__ == '__main__':
    unittest.main()
