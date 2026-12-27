import unittest
from patch_lab import run

class PatchLabTests(unittest.TestCase):
    def test_fails_before_passes_after(self):
        result=run()
        self.assertNotEqual(result["before_exit"],0)
        self.assertEqual(result["after_exit"],0)
        self.assertTrue(result["verified"])
        self.assertTrue(result["synthetic"])
        self.assertIn("diff --git",result["patch"])
