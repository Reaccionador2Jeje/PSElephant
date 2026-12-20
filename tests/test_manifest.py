import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("manifest_validator", ROOT / "tools/manifest/validate.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ManifestValidationTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((ROOT / "catalog/packages/hello-atdev.json").read_text())

    def test_example_manifest_is_valid(self):
        self.assertEqual(validator.validate(self.manifest), [])

    def test_rejects_unknown_fields(self):
        self.manifest["shell_command"] = "not allowed"
        self.assertTrue(any("unknown fields" in error for error in validator.validate(self.manifest)))

    def test_rejects_path_traversal(self):
        self.manifest["entrypoint"] = "USRDIR/../../outside"
        self.assertTrue(any("safe relative path" in error for error in validator.validate(self.manifest)))

    def test_rejects_invalid_digest(self):
        self.manifest["checksums"]["value"] = "not-a-hash"
        self.assertTrue(any("SHA-256" in error for error in validator.validate(self.manifest)))

    def test_rejects_wrong_platform(self):
        self.manifest["platform"] = "ps4"
        self.assertTrue(any("platform" in error for error in validator.validate(self.manifest)))


if __name__ == "__main__":
    unittest.main()
