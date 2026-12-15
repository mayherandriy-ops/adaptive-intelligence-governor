import unittest,tempfile,os
from engine import execute
class EngineTests(unittest.TestCase):
    def test_resume_and_reuse(self):
        with tempfile.TemporaryDirectory() as d:
            calls=[]
            def runner(p,m):
                calls.append(p)
                return {"response":p,"quality_verified":False}
            tasks=[{"prompt":str(i),"model":"test"} for i in range(4)]
            path=os.path.join(d,"jobs.db")
            self.assertEqual(execute(tasks,path,2,runner)["completed"],2)
            self.assertEqual(execute(tasks,path,None,runner)["completed"],4)
            self.assertEqual(execute(tasks,path,None,runner)["status"],"completed")
            self.assertEqual(calls,["0","1","2","3"])
    def test_invalid(self):
        with self.assertRaises(ValueError): execute([{}])
    def test_failure_checkpoint(self):
        with tempfile.TemporaryDirectory() as d:
            path=os.path.join(d,"jobs.db")
            tasks=[{"prompt":"a","model":"m"},{"prompt":"b","model":"m"}]
            def fail(p,m):
                if p=="b": raise RuntimeError("offline")
                return {"response":p}
            with self.assertRaises(RuntimeError): execute(tasks,path,runner=fail)
            calls=[]
            def resume(p,m):
                calls.append(p)
                return {"response":p}
            self.assertEqual(execute(tasks,path,runner=resume)["completed"],2)
            self.assertEqual(calls,["b"])
