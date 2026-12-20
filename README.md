# PSElephant

**AtDev's multiplatform homebrew ecosystem, beginning with PlayStation 3.**

PSElephant's long-term goal is to provide its own documented, verifiable path for supported PS3 hardware. It is **not a HEN theme, HEN installer, or CFW installer**. The project does not currently contain an independent console entry point, jailbreak, or universal installer. No PKG should be advertised as capable of enabling homebrew on stock firmware.

## Current development status

- [x] Repository layout and architecture
- [x] PSL1GHT XMB-style Enable PSElephant application source
- [x] Controller navigation and local section screens
- [x] Package manifest, catalog and source registry formats
- [x] Host-side manifest, catalog and package integrity validators
- [x] Browser-compatible free-store page with search, categories and details
- [x] Informational PS3 commercial-games catalog with search and genre filters
- [x] Host-side package inspection CLI (list, info, verify)
- [x] Store and package manager documentation
- [x] Portable C11 navigation core with host-side tests
- [x] PS3 XMB consumes game titles generated from the canonical JSON catalog
- [x] Native PS3 Store and Sources menus consume generated package/source registries
- [x] Architecture boundaries documented for PS Vita, Wii, Wii U, Switch, Xbox 360 and 3DS
- [ ] Real downloadable homebrew releases in the catalog
- [ ] Native PS3 catalog networking and store UI integration
- [ ] PS3-side package installation backend
- [ ] Installed-app inventory, launch and uninstall backend
- [ ] Signed catalog and publisher tooling
- [ ] Verified independent installation method
- [ ] Hardware-specific compatibility testing

## First hardware test profile

| Field | Current target |
|---|---|
| Console | PS3 Super Slim |
| Model | CECH-4001B |
| Reported firmware | 4.93 |
| Independent installation | Not implemented |
| Verified PSElephant compatibility | Not yet tested |

See [the compatibility matrix](docs/COMPATIBILITY.md), [store compatibility](docs/STORE_COMPATIBILITY.md), and [store development guide](docs/STORE.md).

## Repository layout

| Path | Purpose |
|---|---|
| `homebrew/enable-pselephant` | Native Tiny3D XMB-style PS3 application |
| `core` | Portable C11 navigation and application state core |
| `platforms` | Per-console SDK and adapter boundaries |
| `tools/games` | Native PS3 game catalog code generator |\n| `tools/store` | Native PS3 Store and Sources catalog generator |
| `homebrew/hello-world` | Minimal PSL1GHT diagnostic sample |
| `tools/manifest` | Package metadata validator |
| `tools/catalog` | Catalog validator |
| `tools/package` | Artifact verifier and package inspection CLI |
| `tools/apps` | Persistent application metadata inventory |
| `schemas` | Catalog, manifest and source schemas |
| `catalog` | First-party package and PS3 game catalog data |
| `sources` | Registered store sources and integration status |
| `site` | Project site and free-store web client |
| `docs` | Architecture, compatibility, build and security |
| `.github/workflows` | Automated validation and build workflows |

## Free store

Open [PSElephant Store](https://reaccionador2jeje.github.io/PSElephant/store.html) for authorized homebrew packages, or [PS3 Games](https://reaccionador2jeje.github.io/PSElephant/games.html) for informational commercial-game listings and a browser-local personal library. The page reads the same JSON catalog used by the project, loads package manifests, and offers search, category filtering and package details. It is written with older-browser-friendly XMLHttpRequest and ES5 JavaScript.

The current catalog contains a metadata-only example. It has no published artifact URL or checksum, so the store correctly does not offer a download yet. Real packages will be listed only after authorized redistribution, artifact publication and integrity metadata are confirmed.

## Package manager tools

Requires Python 3.10+; no third-party packages are needed.

```sh
python3 tools/package/manager.py list
python3 tools/package/manager.py info catalog/packages/hello-atdev.json
python3 tools/package/manager.py verify PACKAGE.json PACKAGE.pkg

# Record an application that has already been installed
python3 tools/package/manager.py apps register PACKAGE.json --install-path apps/org.example.package
python3 tools/package/manager.py apps list
python3 tools/package/manager.py apps remove org.example.package
```

These are host-side inspection and verification tools. The package manager also exposes the persistent app inventory through its `apps` subcommands. Inventory commands record or remove metadata only; they do not install, launch, or delete app files. The PSL1GHT application does not yet connect to this host-side database. See [application inventory](docs/APP_INVENTORY.md).

## Build Enable PSElephant

Enable PSElephant is a native PSL1GHT application with a Tiny3D-rendered XMB-inspired interface. Build it in an environment that already has the PS3DEV/PSL1GHT toolchain and Tiny3D installed.

```sh
export PS3DEV=/usr/local/ps3dev
export PSL1GHT="$PS3DEV"
export PATH="$PATH:$PS3DEV/bin:$PS3DEV/ppu/bin:$PS3DEV/spu/bin"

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

The PS3 XMB now uses the portable C11 navigation state machine. Its PS3 game titles and descriptions are generated from `catalog/games.json`. Store networking, package installation, installed-app inventory and launch backends remain unimplemented.

## Validate project data

```sh
python3 tools/manifest/validate.py catalog/packages/hello-atdev.json
python3 tools/catalog/validate.py
python3 tools/sources/validate.py
python3 -m unittest discover -s tests -v
```

## Safety and scope

PSElephant will not claim a console or firmware is supported without reproducible tests. The project will not ship exploit chains, firmware patches, LV2 payloads, or instructions to bypass console security. See [SECURITY.md](docs/SECURITY.md).

## License

MIT. PSL1GHT and PS3DEV are independent upstream projects. PSElephant is not affiliated with or endorsed by Sony.

## PS3 Games catalog

The [PS3 Games catalog](https://reaccionador2jeje.github.io/PSElephant/games.html) is informational and separate from the homebrew store. It supports search, genre filters, game details and a browser-local personal list. It does not host or link to unauthorized commercial game copies. See [docs/GAMES_CATALOG.md](docs/GAMES_CATALOG.md).
\n## Multiplatform architecture\n\nPSElephant uses a portable C11 core with native adapters per console. PS3 is the first implementation; the other target boundaries are documented in [platforms/README.md](platforms/README.md). A documented port is not a claim of a working binary: each target must compile in its own toolchain and pass tests before being marked supported.\n\nThe native PS3 Store and Sources sections are read-only catalog browsers generated from the package and source registries. They display package/source metadata and availability policy; network fetching, downloads, package installation and application launching are not implemented yet. See `platforms/ps3/STORE.md`.\n