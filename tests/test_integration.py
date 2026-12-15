import unittest,tempfile
from autorun import auto
from engine import execute
from policy import classify
class IntegrationTests(unittest.TestCase):
    def test_full_local_pipeline(self):
        with tempfile.TemporaryDirectory() as d:
            tasks=[classify("count words: one two"),classify("normalize whitespace: a   b"),classify("sha256: abc")]
            result=auto(tasks,d)
            self.assertEqual(result["status"],"completed")
            self.assertEqual(result["completed"],3)
            self.assertEqual(result["results"][0]["response"],"2")
            self.assertEqual(result["results"][1]["response"],"a b")
            self.assertEqual(auto(tasks,d)["results"],result["results"])
