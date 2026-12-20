# Publishing a PSElephant package

This workflow publishes metadata for an ordinary PS3 homebrew application. It does not provide a console entry point, bypass retail firmware security, or install homebrew on a stock console. Packages can only be used in an environment that already supports homebrew.

## 1. Build the application

Build the application with the documented PSL1GHT toolchain. Keep the original build output; do not rename an artifact to a different format.

## 2. Calculate the artifact checksum

For an ELF:

```sh
sha256sum PSElephant.elf
```

For a PKG:

```sh
sha256sum PSElephant.pkg
```

Copy the 64-character hexadecimal digest into the package manifest at `checksums.value`. Keep `checksums.algorithm` set to `sha256`.

## 3. Validate and verify

Run the manifest and catalog validators:

```sh
python3 tools/manifest/validate.py catalog/packages/your-package.json
python3 tools/catalog/validate.py
```

Verify that the artifact matches the manifest:

```sh
python3 tools/package/verify.py catalog/packages/your-package.json path/to/your-artifact.elf
```

Use the matching extension for the declared format: `.pkg` for PKG, or `.elf` / `.self` for SELF-format application artifacts.

## 4. Add it to the catalog

Add a catalog entry containing the relative manifest path, package ID, and exact version from the manifest:

```json
{
  "manifest": "packages/your-package.json",
  "id": "org.example.your-package",
  "version": "1.0.0"
}
```

Do not reuse an existing package ID for a different application.

## 5. Submit for review

Include the manifest, artifact source or reproducible build instructions, checksum, license, and test evidence. The CI validates metadata and tests the host-side tooling.

## Security notes

- SHA-256 detects accidental corruption and mismatched downloads; it does not prove who published a file.
- A signed catalog and publisher-key policy are not implemented yet.
- Never claim a package is compatible with a console model or firmware without repeatable hardware testing.
- Do not describe an ordinary PKG as an installer for enabling homebrew on stock firmware.
