# PSElephant

**AtDev's independent PlayStation 3 homebrew research and application ecosystem.**

PSElephant's long-term goal is to provide its own documented, verifiable path for supported PS3 hardware. It is **not a HEN theme, HEN installer, or CFW installer**. The project does not currently contain an independent console entry point, jailbreak, or universal installer. No PKG should be advertised as capable of enabling homebrew on stock firmware.

## Current development status

- [x] Repository layout and architecture
- [x] PSL1GHT sample application source
- [x] Package manifest format and host-side validator
- [x] Manifest and catalog validators
- [x] Manifest and catalog unit tests
- [x] GitHub Actions build/test definitions
- [x] Initial hardware/firmware compatibility policy
- [ ] Verified independent installation method
- [ ] Hardware-specific compatibility testing
- [ ] Launcher, package manager and updater
- [ ] Signed catalog and publisher tooling

## First hardware test profile

| Field | Current target |
|---|---|
| Console | PS3 Super Slim |
| Model | CECH-4001B |
| Reported firmware | 4.93 |
| Independent installation | Not implemented |
| Verified PSElephant compatibility | Not yet tested |

See [the compatibility matrix](docs/COMPATIBILITY.md) for scope and evidence requirements. Package publishers can follow the [publishing guide](docs/PUBLISHING.md). Third-party store support is tracked in the [store compatibility guide](docs/STORE_COMPATIBILITY.md).

## Repository layout

| Path | Purpose |
|---|---|
| `homebrew/hello-world` | Minimal PSL1GHT PPU sample |
| `tools/manifest` | Package metadata validator |
| `schemas` | Package manifest schema |
| `catalog` | First-party package catalog data |
| `sources` | Registered store sources and integration status |
| `tools/sources` | Store source registry validator |
| `docs` | Architecture, compatibility, build and security |
| `site` | Project status and installation information |
| `.github/workflows` | Automated validation and build workflows |

## Build the sample application

This builds a conventional PSL1GHT application for a development environment that already supports running homebrew. It does **not** create an independent installation method for stock firmware.

```sh
export PS3DEV=/usr/local/ps3dev
export PSL1GHT="$PS3DEV"
export PATH="$PATH:$PS3DEV/bin:$PS3DEV/ppu/bin:$PS3DEV/spu/bin"

cd homebrew/hello-world
make
```

To request a PKG from the configured PSL1GHT toolchain, use `make pkg`. A generated PKG is an application package, not an exploit or firmware enabler.

## Validate package metadata

Requires Python 3.10+; no third-party packages are needed.

```sh
python3 tools/manifest/validate.py catalog/packages/hello-atdev.json
python3 tools/catalog/validate.py
python3 tools/sources/validate.py
python3 -m unittest discover -s tests -v

# Verify a published artifact against its manifest checksum
python3 tools/package/verify.py catalog/packages/hello-atdev.json path/to/application.elf
```

## Safety and scope

PSElephant will not claim a console or firmware is supported without reproducible tests. The project will not ship exploit chains, firmware patches, LV2 payloads, or instructions to bypass console security. See [SECURITY.md](docs/SECURITY.md).

## License

MIT. PSL1GHT and PS3DEV are independent upstream projects. PSElephant is not affiliated with or endorsed by Sony.
