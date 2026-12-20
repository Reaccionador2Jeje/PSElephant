#!/usr/bin/env python3
"""Inspect packages and manage PSElephant application inventory metadata.

This CLI does not install, launch, or delete application files. Package
verification checks a local artifact against its manifest before any separate
installation process is considered.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.package.verify import verify
from tools.apps import inventory


def load_manifest(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read manifest {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("manifest root must be an object")
    return value


def command_list(args: argparse.Namespace) -> int:
    try:
        catalog = json.loads(Path(args.catalog).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read catalog: {exc}", file=sys.stderr)
        return 2
    if not isinstance(catalog, dict) or not isinstance(catalog.get("packages"), list):
        print("ERROR: invalid catalog structure", file=sys.stderr)
        return 1
    for item in catalog["packages"]:
        if isinstance(item, dict):
            print(f'{item.get("id", "?")}\\t{item.get("version", "?")}\\t{item.get("manifest", "?")}')
    return 0


def command_info(args: argparse.Namespace) -> int:
    try:
        manifest = load_manifest(Path(args.manifest))
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    for key in ("id", "name", "version", "description", "author", "format", "license", "minimum_core"):
        print(f"{key}: {manifest.get(key, '—')}")
    return 0


def command_verify(args: argparse.Namespace) -> int:
    try:
        manifest = load_manifest(Path(args.manifest))
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = verify(manifest, Path(args.artifact))
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("OK: package artifact passed manifest and SHA-256 verification")
    return 0


def command_apps_list(args: argparse.Namespace) -> int:
    try:
        data = inventory.read_database(Path(args.database))
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if not data["apps"]:
        print("No applications registered.")
        return 0
    for app in data["apps"]:
        print(f'{app["id"]}\\t{app["version"]}\\t{app["install_path"]}')
    return 0


def command_apps_register(args: argparse.Namespace) -> int:
    try:
        inventory.register(Path(args.database), Path(args.manifest), args.install_path)
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print("OK: application metadata registered; no files were installed.")
    return 0


def command_apps_remove(args: argparse.Namespace) -> int:
    try:
        removed = inventory.remove(Path(args.database), args.package_id)
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if not removed:
        print(f"Not registered: {args.package_id}", file=sys.stderr)
        return 1
    print(f"OK: removed {args.package_id} from inventory; files were not deleted.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="PSElephant package and application manager")
    commands = parser.add_subparsers(dest="command", required=True)

    listing = commands.add_parser("list", help="list catalog package entries")
    listing.add_argument("--catalog", default=str(ROOT / "catalog/index.json"))
    listing.set_defaults(run=command_list)

    info = commands.add_parser("info", help="show package manifest details")
    info.add_argument("manifest")
    info.set_defaults(run=command_info)

    check = commands.add_parser("verify", help="verify a local package artifact")
    check.add_argument("manifest")
    check.add_argument("artifact")
    check.set_defaults(run=command_verify)

    apps = commands.add_parser("apps", help="manage installed-app inventory metadata")
    app_commands = apps.add_subparsers(dest="apps_command", required=True)

    app_list = app_commands.add_parser("list", help="list registered applications")
    app_list.add_argument("--database", default=str(inventory.DEFAULT_DB))
    app_list.set_defaults(run=command_apps_list)

    app_register = app_commands.add_parser("register", help="record an application installed by another process")
    app_register.add_argument("manifest")
    app_register.add_argument("--install-path", required=True)
    app_register.add_argument("--database", default=str(inventory.DEFAULT_DB))
    app_register.set_defaults(run=command_apps_register)

    app_remove = app_commands.add_parser("remove", help="remove an inventory record without deleting files")
    app_remove.add_argument("package_id")
    app_remove.add_argument("--database", default=str(inventory.DEFAULT_DB))
    app_remove.set_defaults(run=command_apps_remove)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    raise SystemExit(main())
