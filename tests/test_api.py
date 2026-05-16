"""Flask API 测试"""
import unittest
import json
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.web.server import app, _current_player, _current_battle


class TestFlaskAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        # Reset state
        self.app.post('/api/reset')

    def test_get_classes(self):
        r = self.app.get('/api/classes')
        data = json.loads(r.data)
        self.assertIn("classes", data)
        self.assertGreaterEqual(len(data["classes"]), 3)

    def test_get_enemies(self):
        r = self.app.get('/api/enemies')
        data = json.loads(r.data)
        self.assertIn("enemies", data)
        self.assertGreaterEqual(len(data["enemies"]), 4)

    def test_create_player(self):
        r = self.app.post('/api/player/create',
                          data=json.dumps({"class_id": "warrior", "name": "测试"}),
                          content_type='application/json')
        data = json.loads(r.data)
        self.assertTrue(data["success"])
        self.assertEqual(data["player"]["name"], "测试")

    def test_create_player_invalid(self):
        r = self.app.post('/api/player/create',
                          data=json.dumps({"class_id": "ninja"}),
                          content_type='application/json')
        self.assertEqual(r.status_code, 400)

    def test_get_player_no_create(self):
        r = self.app.get('/api/player')
        self.assertEqual(r.status_code, 400)

    def test_battle_flow(self):
        # Create player
        self.app.post('/api/player/create',
                      data=json.dumps({"class_id": "mage"}),
                      content_type='application/json')
        # Start battle
        r = self.app.post('/api/battle/start',
                          data=json.dumps({"enemies": ["slime"]}),
                          content_type='application/json')
        data = json.loads(r.data)
        self.assertTrue(data["battle_started"])
        # Attack
        r = self.app.post('/api/battle/action',
                          data=json.dumps({"action": "attack"}),
                          content_type='application/json')
        data = json.loads(r.data)
        self.assertIn("actions", data)
        # Get state
        r = self.app.get('/api/battle/state')
        data = json.loads(r.data)
        self.assertIn("turn", data)

    def test_battle_without_player(self):
        r = self.app.post('/api/battle/start',
                          data=json.dumps({"enemies": ["slime"]}),
                          content_type='application/json')
        self.assertEqual(r.status_code, 400)

    def test_battle_state_none(self):
        r = self.app.get('/api/battle/state')
        self.assertEqual(r.status_code, 400)

    def test_reset(self):
        r = self.app.post('/api/reset')
        data = json.loads(r.data)
        self.assertTrue(data["reset"])

    def test_serve_index(self):
        r = self.app.get('/')
        self.assertEqual(r.status_code, 200)


if __name__ == "__main__":
    unittest.main()
