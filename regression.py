"""Local demonstration of a regression test for parsing configuration."""
import unittest

def parse_flag(value):
    normalized=value.strip().lower()
    if normalized in ("true","1","yes"):
        return True
    if normalized in ("false","0","no"):
        return False
    raise ValueError("invalid boolean")

class RegressionTests(unittest.TestCase):
    def test_false_is_not_truthy_string(self):
        self.assertFalse(parse_flag("false"))
    def test_whitespace(self):
        self.assertTrue(parse_flag(" YES "))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse_flag("maybe")

if __name__ == "__main__":
    unittest.main()
