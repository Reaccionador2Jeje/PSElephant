# Architecture

PSElephant is split into independently testable layers.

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

- **Core:** shared configuration and lifecycle.
- **Launcher:** controller-operated application browser.
- **Store:** catalog client and publisher workflow.
- **Package manager:** package inspection and safe install/uninstall on supported homebrew environments.
- **Updater:** signed update metadata and rollback-aware update process.
- **SDK:** templates, headers and documentation for third-party developers.


## PS3 Games XMB milestone

The native Enable PSElephant interface includes a dedicated **PS3 GAMES** category. The current controller-driven menu exposes six informational entries: Uncharted 2, The Last of Us, Gran Turismo 6, LittleBigPlanet 2, Rayman Legends and Minecraft PS3. Selecting an entry opens an informational detail view.

This native milestone is a static catalogue presentation. It does not yet fetch `catalog/games.json`, scan installed titles, launch games, install packages, or verify a game's product code/region. Commercial game files and license data are not distributed. The browser catalogue and native XMB currently remain separate data clients.
