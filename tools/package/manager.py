#!/usr/bin/env python3
"""Inspect and verify PSElephant packages without installing them on the host."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.package.verify import verify


def load_manifest(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read manifest {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("manifest root must be an object")
    return value


def command_list(args: argparse.Namespace) -> int:
    catalog_path = Path(args.catalog)
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read catalog: {exc}", file=sys.stderr)
        return 2
    if not isinstance(catalog, dict) or not isinstance(catalog.get("packages"), list):
        print("ERROR: invalid catalog structure", file=sys.stderr)
        return 1
    for item in catalog["packages"]:
        if isinstance(item, dict):
            print(f'{item.get("id", "?")}\t{item.get("version", "?")}\t{item.get("manifest", "?")}')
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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="PSElephant package manager tools")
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
    return parser


def main() -> int:
    args = build_parser().parse_args()
    return args.run(args)


if __name__ == "__main__":
    raise SystemExit(main())
