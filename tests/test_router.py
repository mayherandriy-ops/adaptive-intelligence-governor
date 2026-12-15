import unittest
from router import route
class RouterTests(unittest.TestCase):
    def test_local(self):
        def forbidden(*args): raise AssertionError("Unexpected model call")
        self.assertEqual(route({"kind":"count","prompt":"a b"},forbidden)["response"],"2")
        self.assertEqual(route({"kind":"normalize","prompt":" a  b "},forbidden)["response"],"a b")
    def test_model(self):
        self.assertEqual(route({"prompt":"a","model":"m"},lambda p,m:{"response":p+m})["response"],"am")
    def test_unknown(self):
        with self.assertRaises(ValueError): route({"kind":"unknown","prompt":"a"},None)
