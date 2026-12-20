import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANAGER = ROOT / "tools/package/manager.py"


class PackageManagerCliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(MANAGER), *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_list_shows_catalog_entry(self):
        result = self.run_cli("list")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("org.atdev.hello", result.stdout)

    def test_info_shows_manifest_details(self):
        result = self.run_cli("info", "catalog/packages/hello-atdev.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("name: Hello AtDev", result.stdout)
        self.assertIn("version: 1.0.0", result.stdout)

    def test_info_rejects_missing_file(self):
        result = self.run_cli("info", "catalog/packages/missing.json")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("cannot read manifest", result.stderr)


if __name__ == "__main__":
    unittest.main()
