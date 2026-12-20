#!/usr/bin/env python3
"""Validate the PSElephant third-party store source registry."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "sources" / "index.json"
ID_RE = re.compile(r"^[a-z0-9]+([.-][a-z0-9]+)*$")
FIELDS = {
    "id", "name", "kind", "status", "enabled", "supports_import",
    "homepage", "requirements", "import_policy", "notes",
}
OPTIONAL_FIELDS = {"index_url"}
KINDS = {"pselephant-json", "legacy-ps3-store"}
STATUSES = {"active", "under-review", "reference-only"}
REQUIREMENTS = {"none", "hen", "cfw"}
POLICY = "homebrew-and-authorized-content-only"


def valid_https_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc) and not any(c.isspace() for c in value)


def validate(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict) or set(data) != {"schema_version", "sources"}:
        return ["registry must contain exactly schema_version and sources"]
    if data["schema_version"] != 1 or isinstance(data["schema_version"], bool):
        errors.append("schema_version must be 1")
    sources = data["sources"]
    if not isinstance(sources, list) or not sources:
        return errors + ["sources must be a non-empty array"]

    seen: set[str] = set()
    for i, source in enumerate(sources):
        prefix = f"sources[{i}]"
        if not isinstance(source, dict) or not FIELDS.issubset(source) or set(source) - FIELDS - OPTIONAL_FIELDS:
            errors.append(f"{prefix} has missing or unknown fields")
            continue
        sid = source["id"]
        if not isinstance(sid, str) or not ID_RE.fullmatch(sid):
            errors.append(f"{prefix}.id is invalid")
        elif sid in seen:
            errors.append(f"{prefix}.id is duplicated: {sid}")
        else:
            seen.add(sid)
        if not isinstance(source["name"], str) or not source["name"].strip():
            errors.append(f"{prefix}.name must be a non-empty string")
        if not isinstance(source["kind"], str) or source["kind"] not in KINDS:
            errors.append(f"{prefix}.kind is unsupported")
        if not isinstance(source["status"], str) or source["status"] not in STATUSES:
            errors.append(f"{prefix}.status is unsupported")
        if not isinstance(source["enabled"], bool) or not isinstance(source["supports_import"], bool):
            errors.append(f"{prefix}.enabled and supports_import must be booleans")
        if source["supports_import"] and (source["kind"] != "pselephant-json" or source["status"] != "active" or not source["enabled"]):
            errors.append(f"{prefix} cannot import unless it is an enabled active PSElephant JSON source")
        if not valid_https_url(source["homepage"]):
            errors.append(f"{prefix}.homepage must be an HTTPS URL")
        if "index_url" in source and source["index_url"] is not None and not valid_https_url(source["index_url"]):
            errors.append(f"{prefix}.index_url must be null or an HTTPS URL")
        reqs = source["requirements"]
        if not isinstance(reqs, list):
            errors.append(f"{prefix}.requirements must be an array")
        elif any(not isinstance(req, str) or req not in REQUIREMENTS for req in reqs):
            errors.append(f"{prefix}.requirements contains unsupported values")
        elif len(reqs) != len(set(reqs)):
            errors.append(f"{prefix}.requirements contains duplicates")
        if source["import_policy"] != POLICY:
            errors.append(f"{prefix}.import_policy must enforce authorized-content-only imports")
        if not isinstance(source["notes"], str) or len(source["notes"]) > 500:
            errors.append(f"{prefix}.notes must be a string of at most 500 characters")
    return errors


def main() -> int:
    try:
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read source registry: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("OK: store source registry is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
