# PSElephant

**AtDev's independent PlayStation 3 homebrew research and application ecosystem.**

PSElephant's long-term goal is to provide its own documented, verifiable path for supported PS3 hardware. It is **not a HEN theme, HEN installer, or CFW installer**. The project does not currently contain an independent console entry point, jailbreak, or universal installer. No PKG should be advertised as capable of enabling homebrew on stock firmware.

## Current development status

- [x] Repository layout and architecture
- [x] PSL1GHT XMB-style Enable PSElephant application source
- [x] Controller navigation and local section screens
- [x] Package manifest format and host-side validator
- [x] Manifest and catalog validators
- [x] Manifest and catalog unit tests
- [x] GitHub Actions build/test definitions
- [x] Initial hardware/firmware compatibility policy
- [ ] Verified independent installation method
- [ ] Hardware-specific compatibility testing
- [ ] Store networking, package manager and updater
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
| `homebrew/enable-pselephant` | Native Tiny3D XMB-style PS3 application |
| `homebrew/hello-world` | Minimal PSL1GHT diagnostic sample |
| `tools/manifest` | Package metadata validator |
| `schemas` | Package manifest schema |
| `catalog` | First-party package catalog data |
| `sources` | Registered store sources and integration status |
| `tools/sources` | Store source registry validator |
| `docs` | Architecture, compatibility, build and security |
| `site` | Project status and installation information |
| `.github/workflows` | Automated validation and build workflows |

## Build Enable PSElephant

Enable PSElephant is a native PSL1GHT application with a Tiny3D-rendered XMB-inspired interface. Build it in an environment that already has the PS3DEV/PSL1GHT toolchain and Tiny3D installed.

```sh
export PS3DEV=/usr/local/ps3dev
export PSL1GHT="$PS3DEV"
export PATH="$PATH:$PS3DEV/bin:$PS3DEV/ppu/bin:$PS3DEV/spu/bin"

# Build and install Tiny3D into PORTLIBS
git clone https://github.com/wargio/Tiny3D.git
make -C Tiny3D/lib install

cd homebrew/enable-pselephant
make clean
make
```

To create a package in a supported development environment, run `make pkg`. This is an ordinary homebrew application package; it does not enable homebrew on stock retail firmware.

### Controller

- D-pad left/right: switch XMB categories.
- D-pad up/down: move through sections.
- Cross: open a section.
- Circle: go back.
- Triangle: toggle controller help.
- PS button: open the system menu; choose Quit Game to exit.

The 0.1.0 application currently provides local navigation and status screens. Store browsing, network access, package installation, and console model/firmware identification are not implemented yet. Hardware compatibility remains unverified.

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
