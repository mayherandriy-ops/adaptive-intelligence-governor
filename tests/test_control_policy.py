import unittest,tempfile
from pathlib import Path
from control import control
from policy import classify
class ControlPolicyTests(unittest.TestCase):
    def test_commands(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(control(d,"STATUS")["status"],"not_started")
            self.assertFalse(control(d,"PAUSE")["acknowledged"])
            self.assertEqual(Path(d,"control.txt").read_text(),"PAUSE")
            control(d,"RESUME")
            self.assertEqual(Path(d,"control.txt").read_text(),"AUTO")
    def test_route(self):
        self.assertEqual(classify("Порахуй слова: один два"),{"kind":"count","prompt":"один два"})
        self.assertEqual(classify("Explain history","local")["model"],"local")
        with self.assertRaises(ValueError): classify("Explain history")
