import unittest
from local_manifest import validate
class LocalManifestTest(unittest.TestCase):
    def test_allow(self):
        self.assertEqual(validate([{"kind":"count","prompt":"a"}])[0]["kind"],"count")
    def test_deny(self):
        for x in [[],[{"kind":"cloud","prompt":"a"}],[{"kind":"generate","prompt":"a"}],[{"kind":"count","prompt":"a","model":"x"}]]:
            with self.assertRaises(ValueError): validate(x)
