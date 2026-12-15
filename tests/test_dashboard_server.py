import unittest,tempfile,json
from pathlib import Path
from dashboard_server import snapshot
class DashboardTests(unittest.TestCase):
    def test_empty(self):
        with tempfile.TemporaryDirectory() as d:
            s=snapshot(d)
            self.assertEqual(s["execution"]["status"],"not_started")
            self.assertIsNone(s["subscription_usage"])
    def test_redact(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"status.json").write_text(json.dumps({"status":"completed","results":["private"],"error":"secret"}))
            self.assertEqual(snapshot(d)["execution"],{"status":"completed"})
