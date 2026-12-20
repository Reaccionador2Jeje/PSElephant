# Store compatibility and source adapters

PSElephant separates a store's catalog format from the application package format. A store source is not automatically a compatible installer.

## Compatibility levels

| Level | Meaning |
|---|---|
| Reference only | Source is listed for research. PSElephant does not fetch or install from it. |
| Metadata import | A documented, machine-readable catalog can be read and filtered. |
| Verified package | An individual homebrew package has a valid manifest, permitted distribution terms, integrity metadata, and a reproducible test record. |
| Native integration | A source has a maintained adapter and passes automated tests against fixture catalogs. |

A source must not be marked as supported merely because its PKG installs in a HEN environment.

## Initial source registry

The machine-readable registry is `sources/index.json`, validated against `schemas/store-sources.schema.json`.

- **PSElephant Official** is the first-party JSON catalog.
- **VideoStore SCZ** is currently reference-only. Its public repository describes a PS3 store for HEN, but we have not verified a documented public catalog API, a stable export format, or permission to mirror its files. Therefore PSElephant does not claim direct compatibility or import support yet.

## Adapter contract

Future adapters should normalize external metadata into the PSElephant package manifest:

- stable package ID and version;
- title, description, publisher and license;
- PS3 architecture and required runtime environment;
- content category and distribution authorization;
- canonical artifact URL, size and SHA-256;
- publisher signature or an explicit unsigned/untrusted status.

Adapters must be read-only during discovery. They must not execute downloaded content, install HEN/CFW fixes, alter firmware, or silently add repositories. The user must be able to inspect a package before installation.

## Content and trust policy

PSElephant's import pipeline is limited to homebrew, free utilities, and other content whose publisher has authorized redistribution. Commercial game images, copyrighted game packages, DLC, license files, and unauthorized copies are not imported or mirrored.

A SHA-256 digest detects corruption; it does not establish publisher identity. Until signed catalogs and trusted publisher keys are implemented, imported metadata must be displayed as unverified.

## Environment compatibility

Legacy PS3 stores may require HEN or a particular CFW/fix. That requirement belongs to the external store, not to PSElephant. The launcher must show environment requirements and must never imply that PSElephant can supply or activate HEN/CFW.

## Adding a new source

1. Confirm the source publishes a documented catalog/export format.
2. Confirm its terms allow the proposed metadata and artifact distribution.
3. Add a source entry to `sources/index.json` with `enabled: false` and `supports_import: false`.
4. Implement an isolated adapter and fixture-based tests.
5. Enable the source only after schema validation, security review, and repeatable tests.
