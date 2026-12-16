import unittest
from unittest.mock import patch

from app import app


class DemoAppTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    @patch.dict("os.environ", {"APP_VERSION": "test-commit"})
    def test_index_shows_image_version(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json,
            {"application": "demo-app", "version": "test-commit"},
        )

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"status": "ok"})
