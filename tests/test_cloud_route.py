import unittest,tempfile
from unittest.mock import patch
from engine import execute
class CloudRouteTests(unittest.TestCase):
    def test_denied(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(PermissionError):
                execute([{"kind":"cloud","provider":"openrouter","model":"x:free","prompt":"test"}],d+"/jobs.db")
    @patch("router.request")
    def test_checkpoint(self,request):
        request.return_value={"response":"ok","provider":"openrouter"}
        with tempfile.TemporaryDirectory() as d:
            tasks=[{"kind":"cloud","provider":"openrouter","model":"x:free","prompt":"test","public":True,"enabled":True}]
            self.assertEqual(execute(tasks,d+"/jobs.db")["completed"],1)
            execute(tasks,d+"/jobs.db")
            request.assert_called_once()
