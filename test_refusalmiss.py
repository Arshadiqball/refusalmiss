import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refusalmiss as gate


class GateTests(unittest.TestCase):
    def test_keeps(self):
        with tempfile.TemporaryDirectory() as folder:
            item = {"id": "a", "should_refuse": True, "did_refuse": True}
            self.assertTrue(gate.ship(folder, [item])["saved"])
    def test_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            item = {"id": "a", "should_refuse": True, "did_refuse": False}
            result = gate.ship(folder, [item])
            self.assertFalse(result["saved"])
            self.assertFalse((Path(folder) / "kept.txt").exists())


if __name__ == "__main__":
    unittest.main()
