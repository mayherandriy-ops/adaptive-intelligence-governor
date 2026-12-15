import unittest,tempfile,json
from unittest.mock import patch
from pathlib import Path
from cli import main
class CliCloudTests(unittest.TestCase):
    def test_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"tasks.json"
            tasks=[{"kind":"cloud","provider":"openrouter","model":"x:free","prompt":"public test","public":True,"enabled":True}]
            p.write_text(json.dumps(tasks))
            with patch("sys.argv",["cli.py","run",str(p)]),patch("cli.auto",return_value={"status":"completed"}) as auto:
                self.assertEqual(main(),0)
                self.assertEqual(auto.call_args.args[0],tasks)
    def test_providers(self):
        with patch("sys.argv",["cli.py","providers"]),patch("cli.provider_status",return_value=[]) as status:
            self.assertEqual(main(),0)
            status.assert_called_once()
