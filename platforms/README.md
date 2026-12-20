# PSElephant platform ports

The shared runtime is portable C11 and excludes console SDK headers. Every port supplies native input, graphics, filesystem, package and lifecycle adapters. Binaries and SDK types are never shared between targets.

| Platform | Toolchain family | Native output | Status |
|---|---|---|---|
| PS3 | PSL1GHT / PS3DEV + Tiny3D | ELF / SELF / optional PKG | First implementation |
| PS Vita | VitaSDK | VPK | Architecture defined |
| Wii | devkitPPC / libogc | DOL | Architecture defined |
| Wii U | devkitPPC / wut | RPX / RPL | Architecture defined |
| Switch | devkitA64 / libnx | NRO / NACP | Architecture defined |
| Xbox 360 | nxdk evaluation target | XEX | Architecture defined |
| 3DS | devkitARM / libctru | 3DSX / CIA | Architecture defined |

These are target/toolchain mappings, not claims that PSElephant already runs on them.

## Adapter contract
Each port implements lifecycle, normalized controller input, graphics presentation, app-owned storage, package verification, and a capability report. The shared core must not include console SDK headers.

## Platform design
- PS3: PSL1GHT process/pad/sysutil and Tiny3D rendering; shared C state machine.
- Vita: VitaSDK lifecycle, touchscreen/buttons, handheld-first UI and VPK packaging.
- Wii: libogc video/WPAD/filesystem and TV-first Wiimote navigation.
- Wii U: wut lifecycle, VPAD/WPAD and separate TV/GamePad presentation.
- Switch: libnx applet/HID/filesystem and handheld/docked layouts.
- Xbox 360: XEX lifecycle, controller, graphics and storage adapter; distinct from other Xbox generations.
- 3DS: libctru apt/HID/gfx/filesystem; lower-screen navigation and upper-screen details.

Ports are implemented only when their toolchains can be installed in CI and their adapters compile. PS3 remains the first shipping target.
