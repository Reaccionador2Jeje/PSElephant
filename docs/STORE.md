# PSElephant Store and package tools

## Store website

Open `site/store.html` through GitHub Pages. It loads `catalog/index.json`, fetches each referenced manifest, checks that the manifest ID and version match the catalog entry, and provides search, category filtering and a details view. The page uses XMLHttpRequest and ES5-style JavaScript for older browser compatibility.

A manifest without a published artifact URL and SHA-256 is metadata-only. The UI must not offer a download for it. The current example package is metadata-only and is not a real downloadable release.

## Package manager tools

The host-side inspection CLI is:

```sh
python3 tools/package/manager.py list
python3 tools/package/manager.py info catalog/packages/hello-atdev.json
python3 tools/package/manager.py verify PACKAGE.json PACKAGE.pkg
```

These commands list catalog entries, inspect manifests and verify local artifacts. They do not install packages on the host or console. Console installation requires a separately implemented PS3-side package backend and a homebrew-capable environment.

## Trust rules

- Only homebrew, free utilities and content authorized for redistribution may be listed for download.
- Catalog metadata is untrusted input.
- Verify the manifest and SHA-256 before offering a package.
- SHA-256 detects corruption but does not prove publisher identity.
- A future signed catalog and trusted publisher-key mechanism is required before claiming publisher authenticity.
