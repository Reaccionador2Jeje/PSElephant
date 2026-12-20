#!/usr/bin/env python3
"""Validate PSElephant package manifests using only the Python standard library."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"^[a-z0-9]+([.-][a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?$")
CORE_RE = re.compile(r"^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)$")
SHA256_RE = re.compile(r"^[a-fA-F0-9]{64}$")
ENTRY_RE = re.compile(r"^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))([A-Za-z0-9._-]+/)*[A-Za-z0-9._-]+$")

REQUIRED = {
    "schema_version", "id", "name", "version", "description", "author",
    "platform", "architecture", "format", "license", "entrypoint",
    "minimum_core", "files", "checksums",
}
ALLOWED = REQUIRED


def validate(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["manifest root must be a JSON object"]

    missing = sorted(REQUIRED - data.keys())
    extra = sorted(data.keys() - ALLOWED)
    if missing:
        errors.append("missing fields: " + ", ".join(missing))
    if extra:
        errors.append("unknown fields: " + ", ".join(extra))

    def string_field(key: str, max_len: int, min_len: int = 1) -> str | None:
        value = data.get(key)
        if not isinstance(value, str) or not min_len <= len(value) <= max_len:
            errors.append(f"{key} must be a string of {min_len}..{max_len} characters")
            return None
        return value

    if data.get("schema_version") != 1 or isinstance(data.get("schema_version"), bool):
        errors.append("schema_version must equal integer 1")

    package_id = string_field("id", 120)
    if package_id is not None and not ID_RE.fullmatch(package_id):
        errors.append("id must contain lowercase letters, digits, dots or hyphens")

    string_field("name", 80)
    version = string_field("version", 80)
    if version is not None and not SEMVER_RE.fullmatch(version):
        errors.append("version must use semantic versioning (MAJOR.MINOR.PATCH)")

    string_field("description", 300)
    string_field("author", 80)

    if data.get("platform") != "ps3":
        errors.append("platform must be 'ps3'")
    if data.get("architecture") != "cell-be":
        errors.append("architecture must be 'cell-be'")
    if data.get("format") not in {"pkg", "self"}:
        errors.append("format must be 'pkg' or 'self'")

    string_field("license", 40)
    entrypoint = string_field("entrypoint", 240)
    if entrypoint is not None and not ENTRY_RE.fullmatch(entrypoint):
        errors.append("entrypoint must be a safe relative path without '..' segments")

    minimum_core = string_field("minimum_core", 40)
    if minimum_core is not None and not CORE_RE.fullmatch(minimum_core):
        errors.append("minimum_core must use MAJOR.MINOR.PATCH")

    files = data.get("files")
    if not isinstance(files, list) or any(not isinstance(item, str) or not item for item in files):
        errors.append("files must be an array of non-empty strings")

    checksums = data.get("checksums")
    if not isinstance(checksums, dict):
        errors.append("checksums must be an object")
    else:
        if set(checksums) != {"algorithm", "value"}:
            errors.append("checksums must contain exactly algorithm and value")
        if checksums.get("algorithm") != "sha256":
            errors.append("checksums.algorithm must be 'sha256'")
        digest = checksums.get("value")
        if digest is not None and (not isinstance(digest, str) or not SHA256_RE.fullmatch(digest)):
            errors.append("checksums.value must be null or a 64-character SHA-256 hex digest")

    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(f"usage: {Path(argv[0]).name} MANIFEST.json", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"error: cannot read {path}: {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        return 2

    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: {path} is a valid PSElephant package manifest")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
