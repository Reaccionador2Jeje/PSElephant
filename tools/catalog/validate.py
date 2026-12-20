#!/usr/bin/env python3
"""Validate the PSElephant catalog and every referenced package manifest."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# Add the repository root so the shared validator imports in CLI and tests.
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.manifest.validate import validate as validate_manifest

CATALOG = ROOT / "catalog" / "index.json"
MANIFEST_PATH_RE = re.compile(r"^packages/[a-z0-9]+([.-][a-z0-9]+)*\.json$")
VERSION_RE = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9]*)(-[0-9A-Za-z.-]+)?$")


def validate_catalog(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["catalog root must be a JSON object"]
    if set(data) != {"schema_version", "catalog_version", "packages"}:
        errors.append("catalog must contain exactly schema_version, catalog_version and packages")
    for field in ("schema_version", "catalog_version"):
        value = data.get(field)
        if not isinstance(value, int) or isinstance(value, bool) or value < 1:
            errors.append(f"{field} must be a positive integer")

    packages = data.get("packages")
    if not isinstance(packages, list):
        errors.append("packages must be an array")
        return errors

    seen_ids: set[str] = set()
    seen_manifests: set[str] = set()
    for index, item in enumerate(packages):
        prefix = f"packages[{index}]"
        if not isinstance(item, dict) or set(item) != {"manifest", "id", "version"}:
            errors.append(f"{prefix} must contain exactly manifest, id and version")
            continue
        manifest = item.get("manifest")
        package_id = item.get("id")
        version = item.get("version")
        if not isinstance(manifest, str) or not MANIFEST_PATH_RE.fullmatch(manifest):
            errors.append(f"{prefix}.manifest must be a safe packages/<name>.json path")
        elif manifest in seen_manifests:
            errors.append(f"{prefix}.manifest is duplicated: {manifest}")
        else:
            seen_manifests.add(manifest)
            target = ROOT / "catalog" / manifest
            if not target.is_file():
                errors.append(f"{prefix}.manifest does not exist: {manifest}")
            else:
                try:
                    package_data = json.loads(target.read_text(encoding="utf-8"))
                    for message in validate_manifest(package_data):
                        errors.append(f"{prefix} ({manifest}): {message}")
                    if isinstance(package_data, dict):
                        if package_data.get("id") != package_id:
                            errors.append(f"{prefix}.id does not match its manifest")
                        if package_data.get("version") != version:
                            errors.append(f"{prefix}.version does not match its manifest")
                except (OSError, json.JSONDecodeError) as exc:
                    errors.append(f"{prefix} cannot read manifest: {exc}")

        if not isinstance(package_id, str) or not package_id:
            errors.append(f"{prefix}.id must be a non-empty string")
        elif package_id in seen_ids:
            errors.append(f"{prefix}.id is duplicated: {package_id}")
        else:
            seen_ids.add(package_id)
        if not isinstance(version, str) or not VERSION_RE.fullmatch(version):
            errors.append(f"{prefix}.version must use semantic versioning")
    return errors


def main() -> int:
    try:
        data = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read catalog: {exc}", file=sys.stderr)
        return 2
    errors = validate_catalog(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("OK: catalog and referenced package manifests are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
