import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "tools/apps/inventory.py"
MANIFEST = ROOT / "catalog/packages/hello-atdev.json"


class AppInventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.database = Path(self.temp.name) / "state" / "installed.json"

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(INVENTORY), "--database", str(self.database), *args],
            cwd=ROOT, text=True, capture_output=True, check=False,
        )

    def test_register_list_and_remove_metadata(self):
        result = self.run_cli("register", str(MANIFEST), "--install-path", "apps/org.atdev.hello")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(self.database.read_text(encoding="utf-8"))
        self.assertEqual(data["apps"][0]["id"], "org.atdev.hello")
        listed = self.run_cli("list")
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertIn("org.atdev.hello", listed.stdout)
        removed = self.run_cli("remove", "org.atdev.hello")
        self.assertEqual(removed.returncode, 0, removed.stderr)
        self.assertEqual(json.loads(self.database.read_text())["apps"], [])

    def test_rejects_path_traversal(self):
        result = self.run_cli("register", str(MANIFEST), "--install-path", "../outside")
        self.assertEqual(result.returncode, 2)
        self.assertIn("safe relative path", result.stderr)
        self.assertFalse(self.database.exists())

    def test_rejects_dot_only_path(self):
        result = self.run_cli("register", str(MANIFEST), "--install-path", ".")
        self.assertEqual(result.returncode, 2)
        self.assertIn("safe relative path", result.stderr)

    def test_rejects_duplicate_registration(self):
        first = self.run_cli("register", str(MANIFEST), "--install-path", "apps/hello")
        second = self.run_cli("register", str(MANIFEST), "--install-path", "apps/hello-copy")
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 2)
        self.assertIn("already registered", second.stderr)

    def test_remove_does_not_claim_files_deleted(self):
        result = self.run_cli("remove", "org.missing.app")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Not registered", result.stderr)


if __name__ == "__main__":
    unittest.main()
