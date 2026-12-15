import unittest
from unittest.mock import patch
from gateway import request
class GatewayTests(unittest.TestCase):
    def test_denied(self):
        for provider,model,public,enabled in [("gemini","x",True,True),("openrouter","x",True,True),("openrouter","x:free",False,True),("openrouter","x:free",True,False)]:
            with self.assertRaises(PermissionError): request(provider,model,"test",public,enabled)
    @patch.dict("os.environ",{"OPENROUTER_API_KEY":"secret"})
    def test_mock(self):
        result=request("openrouter","x:free","test",True,True,lambda req:{"choices":[{"message":{"content":"ok"}}]})
        self.assertEqual(result["response"],"ok")
    @patch.dict("os.environ",{"OPENROUTER_API_KEY":"secret"})
    def test_redaction(self):
        def fail(req): raise ValueError("secret")
        with self.assertRaisesRegex(RuntimeError,"no paid fallback"): request("openrouter","x:free","test",True,True,fail)
