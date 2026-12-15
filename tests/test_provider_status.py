import unittest
from unittest.mock import patch
from provider_status import status
class StatusTests(unittest.TestCase):
    @patch.dict("os.environ",{"OPENROUTER_API_KEY":"secret"})
    def test_no_secret(self):
        rows=status()
        self.assertTrue(rows[0]["key_present"])
        self.assertNotIn("secret",str(rows))
        self.assertFalse(rows[0]["live_verified"])
