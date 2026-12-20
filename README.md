# PSElephant

**AtDev's PlayStation 3 homebrew ecosystem.** PSElephant is an open-source project built with the PSL1GHT SDK. The first milestone is a small, real PS3 homebrew application plus a host-side package-manifest validator.

> This project does not install custom firmware, exploit the console, patch LV2, or bypass platform protections. It targets homebrew-capable development/test environments and documented PSL1GHT APIs.

## Repository status

- [x] Repository layout and architecture
- [x] PS3 application source (`homebrew/hello-world`)
- [x] PSL1GHT Makefile
- [x] Package manifest format and validator
- [x] Unit tests for manifest validation
- [x] GitHub Actions workflow
- [ ] Store service and signed catalog
- [ ] Launcher UI
- [ ] Updater
- [ ] SDK for third-party apps

## Components

| Path | Purpose |
|---|---|
| `homebrew/hello-world` | First PPU homebrew application |
| `tools/manifest` | Validate PSElephant package metadata |
| `schemas` | JSON Schema for package manifests |
| `catalog` | Example catalog document |
| `docs` | Architecture, build and security notes |
| `.github/workflows` | Host tests and PS3 build |

## Build the PS3 application

PSElephant uses the PS3DEV toolchain and PSL1GHT. The official PS3DEV project documents prebuilt SDK releases and the environment variables below:

```sh
export PS3DEV=/usr/local/ps3dev
export PSL1GHT="$PS3DEV"
export PATH="$PATH:$PS3DEV/bin:$PS3DEV/ppu/bin:$PS3DEV/spu/bin"

cd homebrew/hello-world
make
```

The build produces `PSElephant.elf` and `PSElephant.self`. To request a package, run `make pkg` in the same directory; package generation depends on the installed packaging tools and metadata supported by the selected PSL1GHT toolchain.

## Validate package metadata

Requires Python 3.10+; no third-party packages are needed.

```sh
python3 tools/manifest/validate.py catalog/packages/hello-atdev.json
python3 -m unittest discover -s tests -v
```

## Development

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/BUILDING.md](docs/BUILDING.md), and [docs/SECURITY.md](docs/SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).

PSL1GHT and PS3DEV are independent upstream projects; PSElephant is not affiliated with or endorsed by Sony.
