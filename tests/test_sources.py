import json
import unittest
from pathlib import Path

from tools.sources.validate import validate

ROOT = Path(__file__).resolve().parents[1]


class StoreSourceRegistryTests(unittest.TestCase):
    def setUp(self):
        self.registry = json.loads((ROOT / "sources/index.json").read_text(encoding="utf-8"))

    def test_committed_registry_is_valid(self):
        self.assertEqual(validate(self.registry), [])

    def test_rejects_legacy_store_as_importable(self):
        data = json.loads(json.dumps(self.registry))
        legacy = next(source for source in data["sources"] if source["kind"] == "legacy-ps3-store")
        legacy["enabled"] = True
        legacy["supports_import"] = True
        legacy["status"] = "active"
        self.assertTrue(any("cannot import" in error for error in validate(data)))

    def test_rejects_non_https_homepage(self):
        data = json.loads(json.dumps(self.registry))
        data["sources"][0]["homepage"] = "http://example.invalid"
        self.assertTrue(any("homepage" in error for error in validate(data)))

    def test_rejects_duplicate_source_ids(self):
        data = json.loads(json.dumps(self.registry))
        data["sources"].append(dict(data["sources"][0]))
        self.assertTrue(any("duplicated" in error for error in validate(data)))

    def test_rejects_unknown_requirement(self):
        data = json.loads(json.dumps(self.registry))
        data["sources"][0]["requirements"] = ["unknown"]
        self.assertTrue(any("requirements" in error for error in validate(data)))


if __name__ == "__main__":
    unittest.main()
