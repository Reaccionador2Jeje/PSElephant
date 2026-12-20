#!/usr/bin/env python3
"""Verify a package artifact against its PSElephant manifest SHA-256."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.manifest.validate import validate as validate_manifest


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify(manifest: object, artifact: Path) -> list[str]:
    errors = validate_manifest(manifest)
    if errors:
        return [f"invalid manifest: {message}" for message in errors]
    assert isinstance(manifest, dict)

    checksum = manifest["checksums"]["value"]
    if checksum is None:
        return ["manifest has no published SHA-256 checksum"]
    if not artifact.is_file():
        return [f"artifact does not exist or is not a regular file: {artifact}"]
    if artifact.stat().st_size == 0:
        return ["artifact is empty"]

    expected_suffixes = {
        "pkg": {".pkg"},
        "self": {".self", ".elf"},
    }
    if artifact.suffix.lower() not in expected_suffixes[manifest["format"]]:
        allowed = ", ".join(sorted(expected_suffixes[manifest["format"]]))
        errors.append(f"artifact extension must be one of: {allowed}")
        return errors

    actual = sha256_file(artifact)
    if actual.lower() != checksum.lower():
        errors.append(f"SHA-256 mismatch: expected {checksum.lower()}, got {actual}")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(f"usage: {Path(argv[0]).name} MANIFEST.json ARTIFACT", file=sys.stderr)
        return 2
    manifest_path, artifact_path = map(Path, argv[1:])
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"ERROR: cannot read manifest: {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid manifest JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        return 2

    errors = verify(manifest, artifact_path)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: {artifact_path} matches the manifest SHA-256")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
