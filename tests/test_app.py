"""Unit tests for the Flask application."""

import unittest
from app.app import app


class TestApp(unittest.TestCase):
    """Test cases for endpoints."""

    def setUp(self):
        """Set up Flask test client."""
        self.client = app.test_client()

    def test_index(self):
        """Test root endpoint returns 200."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_health(self):
        """Test health endpoint returns 200."""
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "healthy")


if __name__ == "__main__":
    unittest.main()