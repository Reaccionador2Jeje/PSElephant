import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.package.verify import verify

ROOT = Path(__file__).resolve().parents[1]


class PackageArtifactVerificationTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((ROOT / "catalog/packages/hello-atdev.json").read_text())

    def test_accepts_matching_self_artifact(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "hello.elf"
            artifact.write_bytes(b"PSElephant test artifact")
            self.manifest["checksums"]["value"] = hashlib.sha256(artifact.read_bytes()).hexdigest()
            self.assertEqual(verify(self.manifest, artifact), [])

    def test_rejects_checksum_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "hello.elf"
            artifact.write_bytes(b"not the published artifact")
            self.manifest["checksums"]["value"] = "0" * 64
            self.assertTrue(any("SHA-256 mismatch" in error for error in verify(self.manifest, artifact)))

    def test_rejects_missing_checksum(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "hello.elf"
            artifact.write_bytes(b"artifact")
            self.assertTrue(any("no published SHA-256" in error for error in verify(self.manifest, artifact)))

    def test_rejects_wrong_extension(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "hello.pkg"
            artifact.write_bytes(b"artifact")
            self.manifest["checksums"]["value"] = hashlib.sha256(artifact.read_bytes()).hexdigest()
            self.assertTrue(any("extension" in error for error in verify(self.manifest, artifact)))

    def test_rejects_empty_artifact(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "hello.elf"
            artifact.write_bytes(b"")
            self.manifest["checksums"]["value"] = hashlib.sha256(b"").hexdigest()
            self.assertTrue(any("empty" in error for error in verify(self.manifest, artifact)))


if __name__ == "__main__":
    unittest.main()
