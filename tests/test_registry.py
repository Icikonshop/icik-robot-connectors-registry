import copy
import json
import unittest
from pathlib import Path
from registry import Registry

ROOT = Path(__file__).resolve().parents[1]
class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.entry = json.loads((ROOT / "examples/demo-connector.json").read_text())
    def test_find(self):
        self.assertEqual(Registry([self.entry]).find("read-status"), [self.entry])
    def test_unknown_capability(self):
        self.assertEqual(Registry([self.entry]).find("move"), [])
    def test_revoked_excluded(self):
        self.entry["status"] = "revoked"
        r = Registry([self.entry])
        self.assertEqual(r.find("read-status"), [])
        self.assertEqual(r.get(self.entry["connector_id"], "0.1.0")["status"], "revoked")
    def test_experimental_excluded(self):
        self.entry.update(status="experimental", evidence="none")
        self.assertEqual(Registry([self.entry]).find("read-status"), [])
    def test_duplicates(self):
        with self.assertRaises(ValueError):
            Registry([self.entry, self.entry])
    def test_unknown_fields(self):
        self.entry["endpoint"] = "example.invalid"
        with self.assertRaises(ValueError):
            Registry([self.entry])
    def test_copy(self):
        r = Registry([self.entry])
        r.find("read-status")[0]["capabilities"].clear()
        self.assertEqual(r.find("read-status"), [self.entry])
    def test_missing(self):
        self.assertIsNone(Registry([]).get("demo-missing", "0.1.0"))
if __name__ == "__main__":
    unittest.main()
