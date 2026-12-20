# PSElephant USB distribution

## Current status

There is no independent PSElephant installer or USB-enablement image available yet. Do not copy a placeholder, sample ELF, or ordinary application PKG to a console expecting it to enable homebrew on stock firmware.

The first milestone is to define and verify a safe, reproducible distribution format. When an installable artifact exists, this directory will document its exact filename, filesystem requirements, integrity checksum, and supported hardware/firmware combinations.

## Release requirements

A future USB release must include:

- A real artifact produced by the public build workflow.
- A SHA-256 checksum generated from that exact artifact.
- A versioned compatibility statement.
- Clear recovery and failure guidance.
- No claim of support without repeatable hardware testing.

PSElephant is intended to be independent of HEN and CFW. That goal is not yet achieved; no independent installation method is implemented.
