# Architecture

PSElephant is split into independently testable layers. The shared runtime is C11 and does not include console SDK headers. Each console owns its native lifecycle, input, graphics, storage and package adapters.

```text
PS3 XMB
  └── PSElephant homebrew application
        └── future launcher modules
              ├── catalog client
              ├── package metadata reader
              └── settings/state

Host-side services and tools
  ├── manifest validator (Python, implemented)
  ├── catalog document (JSON, initial format)
  ├── package publisher (planned)
  └── update metadata/signature verifier (planned)
```

## Trust boundaries

1. The PS3 application is an ordinary homebrew executable built with PSL1GHT.
2. The host-side validator checks package metadata before publication.
3. A catalog is data, never executable code.
4. Future downloads must use HTTPS, verify a cryptographic digest, and verify a publisher signature before installation.
5. The project will not include exploit chains, firmware patches, LV2 payloads, or mechanisms intended to bypass console security.

## Package identity

Each package has a reverse-DNS `id`, semantic version, platform identifier, entry point, license, and SHA-256 digest. A digest detects accidental corruption; it does not authenticate a publisher. Publisher authentication requires a signature scheme and trusted public keys, which are not implemented in this first milestone.

## Planned components

- **Core:** shared configuration, lifecycle, and a bounded portable application inventory (IDs, versions, safe relative paths, enabled state).
- **Launcher:** controller-operated application browser.
- **Store:** catalog client and publisher workflow.
- **Package manager:** package inspection and safe install/uninstall on supported homebrew environments.
- **Updater:** signed update metadata and rollback-aware update process.
- **SDK:** templates, headers and documentation for third-party developers.


## Shared C11 core\n\nThe portable state machine in `core/src/core.c` handles category navigation, item navigation, opening details, returning and toggling help. It is compiled and tested on the host with a standard C11 compiler. The PS3 application links this same source file; PSL1GHT and Tiny3D types remain confined to the PS3 application.\n\nThe native PS3 game table is generated from `catalog/games.json` by `tools/games/generate_header.py`. The native Store and Sources tables are generated from `catalog/index.json`, package manifests and `sources/index.json` by `tools/store/generate_native_catalog.py`. CI checks that both generated headers are synchronized with their canonical registries. The current Tiny3D bitmap font is ASCII-only, so the generator transliterates accented text for native display while the web catalog retains its original UTF-8.\n\n## Multiplatform boundaries\n\nSee `platforms/README.md` for the per-console toolchain and adapter responsibilities. Current non-PS3 ports are architecture definitions only; no Vita, Wii, Wii U, Switch, Xbox 360 or 3DS executable is claimed to exist.\n\n## PS3 Games XMB milestone

The native Enable PSElephant interface includes a dedicated **PS3 GAMES** category. The current controller-driven menu exposes six informational entries: Uncharted 2, The Last of Us, Gran Turismo 6, LittleBigPlanet 2, Rayman Legends and Minecraft PS3. Selecting an entry opens an informational detail view.

The native game table is generated at build time from `catalog/games.json`; it is not fetched over the network at runtime. The Store and Sources menus are currently read-only: they display catalog metadata, package artifact availability and source policy, but do not fetch remote indexes, download files, install packages or launch apps. The game section does not scan installed titles, launch games, install packages, or verify a game's product code/region. Commercial game files and license data are not distributed.
