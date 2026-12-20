#!/usr/bin/env python3
"""Persistent metadata inventory for applications managed outside this tool.

This module never installs, launches, or deletes application files. It only
records and removes inventory entries after an operator performs those actions.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.manifest.validate import validate as validate_manifest

DEFAULT_DB = Path.home() / ".config" / "pselephant" / "installed-apps.json"
ID_RE = re.compile(r"^[a-z0-9]+([.-][a-z0-9]+)*$")


def safe_relative_path(value: object) -> bool:
    if not isinstance(value, str) or not value or "\\" in value:
        return False
    path = PurePosixPath(value)
    return bool(path.parts) and not path.is_absolute() and all(part not in {"", ".", ".."} for part in path.parts)


def read_database(path: Path) -> dict:
    if not path.exists():
        return {"schema_version": 1, "apps": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read inventory database: {exc}") from exc
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("apps"), list):
        raise ValueError("inventory database has an unsupported or invalid structure")
    seen = set()
    for entry in data["apps"]:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
            raise ValueError("inventory contains an invalid application entry")
        if not ID_RE.fullmatch(entry["id"]) or entry["id"] in seen:
            raise ValueError("inventory contains an invalid or duplicate application ID")
        if not safe_relative_path(entry.get("install_path")):
            raise ValueError(f"inventory entry {entry['id']} has an unsafe install_path")
        seen.add(entry["id"])
    return data


def write_database(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".pselephant-inventory-", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def register(path: Path, manifest_path: Path, install_path: str) -> None:
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read package manifest: {exc}") from exc
    errors = validate_manifest(manifest)
    if errors:
        raise ValueError("invalid package manifest: " + "; ".join(errors))
    if not safe_relative_path(install_path):
        raise ValueError("install path must be a safe relative path without '..' or backslashes")
    data = read_database(path)
    package_id = manifest["id"]
    if any(item["id"] == package_id for item in data["apps"]):
        raise ValueError(f"{package_id} is already registered")
    data["apps"].append({
        "id": package_id,
        "name": manifest["name"],
        "version": manifest["version"],
        "platform": manifest["platform"],
        "architecture": manifest["architecture"],
        "format": manifest["format"],
        "entrypoint": manifest["entrypoint"],
        "install_path": install_path,
    })
    data["apps"].sort(key=lambda item: item["id"])
    write_database(path, data)


def remove(path: Path, package_id: str) -> bool:
    data = read_database(path)
    kept = [item for item in data["apps"] if item["id"] != package_id]
    if len(kept) == len(data["apps"]):
        return False
    data["apps"] = kept
    write_database(path, data)
    return True


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="PSElephant installed-app metadata inventory")
    parser.add_argument("--database", type=Path, default=DEFAULT_DB, help=f"inventory JSON path (default: {DEFAULT_DB})")
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="list registered applications")
    listing.set_defaults(action="list")
    adding = commands.add_parser("register", help="record an app that has already been installed")
    adding.add_argument("manifest", type=Path)
    adding.add_argument("--install-path", required=True, help="safe relative install directory, e.g. apps/org.example.demo")
    adding.set_defaults(action="register")
    deleting = commands.add_parser("remove", help="remove an inventory record (does not delete app files)")
    deleting.add_argument("package_id")
    deleting.set_defaults(action="remove")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.action == "list":
            data = read_database(args.database)
            if not data["apps"]:
                print("No applications registered.")
            for item in data["apps"]:
                print(f'{item["id"]}\\t{item["version"]}\\t{item["install_path"]}')
            return 0
        if args.action == "register":
            register(args.database, args.manifest, args.install_path)
            print("OK: application metadata registered (no files were installed).")
            return 0
        if remove(args.database, args.package_id):
            print(f"OK: removed {args.package_id} from inventory (files were not deleted).")
            return 0
        print(f"Not registered: {args.package_id}", file=sys.stderr)
        return 1
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
