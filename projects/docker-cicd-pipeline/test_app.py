import unittest
from app import payload

class TestApp(unittest.TestCase):
    def test_payload(self):
        self.assertEqual(payload(), b'Hello DevOps\n')
