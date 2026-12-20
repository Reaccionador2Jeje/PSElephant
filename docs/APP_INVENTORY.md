# Package and application manager

The host-side manager provides catalog inspection, manifest inspection,
artifact SHA-256 verification and persistent application-inventory metadata.

## Package commands

```sh
python3 tools/package/manager.py list
python3 tools/package/manager.py info catalog/packages/hello-atdev.json
python3 tools/package/manager.py verify PACKAGE.json PACKAGE.pkg
```

## Application inventory commands

```sh
python3 tools/package/manager.py apps list
python3 tools/package/manager.py apps register catalog/packages/hello-atdev.json \
  --install-path apps/org.atdev.hello
python3 tools/package/manager.py apps remove org.atdev.hello
```

Each `apps` command accepts `--database /path/to/apps.json` for an
alternative inventory location. The default database is
`~/.config/pselephant/installed-apps.json`.

## Scope

The manager does not download, extract, install, launch, update or delete
application files. `verify` checks a local artifact against the manifest's
published SHA-256. `apps register` records metadata for an application
installed by a separate trusted process. `apps remove` removes only that
metadata record. Native PS3 installation and inventory integration remain
unimplemented until the PSL1GHT filesystem and package pipeline are verified.
