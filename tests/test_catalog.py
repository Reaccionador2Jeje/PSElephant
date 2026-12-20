import copy
import json
import unittest
from pathlib import Path

from tools.catalog.validate import validate_catalog

ROOT = Path(__file__).resolve().parents[1]


class CatalogValidationTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / "catalog/index.json").read_text())

    def test_repository_catalog_is_valid(self):
        self.assertEqual(validate_catalog(self.catalog), [])

    def test_rejects_duplicate_package_ids(self):
        self.catalog["packages"].append(copy.deepcopy(self.catalog["packages"][0]))
        self.assertTrue(any("id is duplicated" in error for error in validate_catalog(self.catalog)))

    def test_rejects_unsafe_manifest_path(self):
        self.catalog["packages"][0]["manifest"] = "../outside.json"
        self.assertTrue(any("safe packages" in error for error in validate_catalog(self.catalog)))

    def test_rejects_manifest_version_mismatch(self):
        self.catalog["packages"][0]["version"] = "9.9.9"
        self.assertTrue(any("version does not match" in error for error in validate_catalog(self.catalog)))

    def test_rejects_unknown_catalog_fields(self):
        self.catalog["unexpected"] = True
        self.assertTrue(any("exactly" in error for error in validate_catalog(self.catalog)))


if __name__ == "__main__":
    unittest.main()
