import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from cli import main
from telemetry import report

class CliCountTests(unittest.TestCase):
    def test_count_words_updates_dashboard_data(self):
        with tempfile.TemporaryDirectory() as d:
            manifest=Path(d)/"tasks.json"
            manifest.write_text(json.dumps(["count words: Adaptive Intelligence Governor"]))
            work=Path(d)/"state"
            with patch("sys.argv",["cli.py","--directory",str(work),"run",str(manifest)]):
                self.assertEqual(main(),0)
            metrics=report(str(work))
            self.assertEqual(metrics["completed_steps"],1)
            self.assertEqual(metrics["local_steps"],1)
            status=json.loads((work/"status.json").read_text())
            self.assertEqual(status["results"][0]["response"],"3")
            self.assertEqual(status["status"],"completed")
