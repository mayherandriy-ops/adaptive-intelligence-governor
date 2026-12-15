import unittest,tempfile
from pathlib import Path
from autorun import auto
class AutoTests(unittest.TestCase):
    def test_auto(self):
        with tempfile.TemporaryDirectory() as d:
            calls=[]
            def execute(tasks,path,limit):
                calls.append(limit)
                return {"status":"completed" if len(calls)==4 else "paused"}
            self.assertEqual(auto([],d,executor=execute)["status"],"completed")
            self.assertEqual(calls,[1,1,1,1])
    def test_pause(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"control.txt").write_text("PAUSE")
            self.assertEqual(auto([],d,executor=None)["status"],"pause")
    def test_error(self):
        with tempfile.TemporaryDirectory() as d:
            def fail(*a,**kw): raise RuntimeError("offline")
            self.assertEqual(auto([],d,executor=fail)["status"],"error")
    def test_budget(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(auto([],d,0,executor=None)["status"],"budget_exhausted")
