# PS3 native port

SDK: PSL1GHT / PS3DEV. Renderer: Tiny3D. Input: io/pad.h. Lifecycle: sysutil callbacks.

The shared navigation state machine lives in core/src/core.c. The native PS3 game
list is generated from catalog/games.json by tools/games/generate_header.py, making
the JSON catalog the single source of truth for the browser and XMB title list.

Build from homebrew/enable-pselephant with PSL1GHT configured: make clean && make.
The CI workflow builds this target in the PS3DEV toolchain container. Hardware
compatibility remains unverified until an actual console test.

## Application inventory milestone

The shared C11 API now provides a fixed-capacity (32-record) application
inventory with package-ID validation, safe relative-path checks, duplicate
rejection, lookup, enabled-state changes and metadata removal. Its host test
runs in the portable-core CI step.

The current PS3 XMB screen has not yet been connected to this API. The inventory
is currently in-memory only: no PS3 filesystem scan, persistence, installation,
file deletion or application launch is implemented. Do not interpret a catalog
entry as an installed application.
