import unittest,tempfile
from autorun import auto
from telemetry import report
class TelemetryTests(unittest.TestCase):
    def test_counts(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(report(d)["completed_steps"],0)
            auto([{"kind":"count","prompt":"a b"}],d)
            self.assertEqual(report(d)["local_steps"],1)
            self.assertEqual(report(d)["reported_eval_tokens"],0)
            auto([{"kind":"count","prompt":"a b"}],d)
            self.assertEqual(report(d)["completed_steps"],1)
