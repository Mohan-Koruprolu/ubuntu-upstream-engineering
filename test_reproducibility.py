import json, subprocess, sys, unittest

class MetadataCLI(unittest.TestCase):
    def test_environment_report(self):
        report=json.loads(subprocess.check_output([sys.executable,"reproducibility.py"],text=True,timeout=50))
        self.assertTrue(report["platform"])
        self.assertEqual(report["python3"]["exit_code"],0)
        self.assertTrue(report["python3"]["version"])
