import unittest
from telemetry import cloud_usage
class UsageTests(unittest.TestCase):
    def test_totals(self):
        rows=[{"provider":"openrouter","usage":{"prompt_tokens":10,"completion_tokens":4}},{"provider":"openrouter","usage":{"prompt_tokens":5}},{"route":"local"}]
        self.assertEqual(cloud_usage(rows),{"openrouter":{"completed_requests":2,"reported_prompt_tokens":15,"reported_completion_tokens":4}})
    def test_missing(self):
        self.assertEqual(cloud_usage([]),{})
