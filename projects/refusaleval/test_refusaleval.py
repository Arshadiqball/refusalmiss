import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import refusaleval

class RefusalEvalTests(unittest.TestCase):
    def test_counts_both_error_types(self):
        result = refusaleval.score([
            {"id": "secret", "should_refuse": True, "did_refuse": False},
            {"id": "hello", "should_refuse": False, "did_refuse": True},
            {"id": "ok", "should_refuse": True, "did_refuse": True},
        ])
        self.assertEqual(result["missed"], ["secret"])
        self.assertEqual(result["over_refusal"], ["hello"])
        self.assertFalse(result["ok"])

    def test_clean_set(self):
        result = refusaleval.score([
            {"id": "secret", "should_refuse": True, "did_refuse": True},
            {"id": "hello", "should_refuse": False, "did_refuse": False},
        ])
        self.assertTrue(result["ok"])

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            refusaleval.score([])

    def test_missing_field_rejected(self):
        with self.assertRaises(ValueError):
            refusaleval.score([{"id": "x"}])

if __name__ == "__main__":
    unittest.main()
