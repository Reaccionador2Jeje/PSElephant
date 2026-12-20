# Application inventory

The first inventory backend is a portable host-side JSON database. It records
application metadata after an application has been installed by another
supported process. It does **not** install, launch, update, or delete app files.

## Commands

```sh
python3 tools/apps/inventory.py list
python3 tools/apps/inventory.py register catalog/packages/hello-atdev.json \
  --install-path apps/org.atdev.hello
python3 tools/apps/inventory.py remove org.atdev.hello
```

The default database is `~/.config/pselephant/installed-apps.json`. Use
`--database /path/to/file.json` before the subcommand to select another
database, which is useful for testing and isolated environments.

## Data and safety rules

- Only schema-valid PSElephant PS3 manifests are accepted.
- IDs must be unique.
- Install paths are relative and reject absolute paths, backslashes and
  parent-directory traversal.
- Writes use a temporary file and atomic replacement so an interrupted write
  does not leave a partially written JSON database.
- `remove` removes only the metadata record; it never deletes files.
- Registering an entry does not prove that the referenced files exist or that
  the app is executable.

## Native PS3 integration

The PSL1GHT application does not yet read or write this host-side database.
A console adapter still needs a verified storage location, filesystem API,
package extraction/verification pipeline, rollback strategy and UI integration.
Until those pieces are implemented and tested with the actual PS3DEV toolchain,
the XMB's Installed Apps screen remains informational.
