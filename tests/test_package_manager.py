import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANAGER = ROOT / "tools/package/manager.py"
MANIFEST = "catalog/packages/hello-atdev.json"


class PackageManagerCliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.database = Path(self.temp.name) / "inventory" / "apps.json"

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(MANAGER), *args],
            cwd=ROOT, text=True, capture_output=True, check=False,
        )

    def test_list_shows_catalog_entry(self):
        result = self.run_cli("list")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("org.atdev.hello", result.stdout)

    def test_info_shows_manifest_details(self):
        result = self.run_cli("info", MANIFEST)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("name: Hello AtDev", result.stdout)
        self.assertIn("version: 1.0.0", result.stdout)

    def test_info_rejects_missing_file(self):
        result = self.run_cli("info", "catalog/packages/missing.json")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("cannot read manifest", result.stderr)

    def test_apps_register_list_remove(self):
        db = str(self.database)
        registered = self.run_cli("apps", "register", MANIFEST,
                                  "--install-path", "apps/org.atdev.hello",
                                  "--database", db)
        self.assertEqual(registered.returncode, 0, registered.stderr)
        self.assertIn("no files were installed", registered.stdout)

        listed = self.run_cli("apps", "list", "--database", db)
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertIn("org.atdev.hello", listed.stdout)

        removed = self.run_cli("apps", "remove", "org.atdev.hello", "--database", db)
        self.assertEqual(removed.returncode, 0, removed.stderr)
        self.assertIn("files were not deleted", removed.stdout)
        data = json.loads(self.database.read_text(encoding="utf-8"))
        self.assertEqual(data["apps"], [])

    def test_apps_register_rejects_unsafe_path(self):
        result = self.run_cli("apps", "register", MANIFEST,
                              "--install-path", "../outside",
                              "--database", str(self.database))
        self.assertEqual(result.returncode, 2)
        self.assertIn("safe relative path", result.stderr)
        self.assertFalse(self.database.exists())


if __name__ == "__main__":
    unittest.main()
