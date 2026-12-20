# Enable PSElephant

Enable PSElephant is the controller-operated PS3 application for the PSElephant project.

## Controls

- D-pad left/right: switch XMB categories.
- D-pad up/down: select a section.
- Cross: open the selected section.
- Circle: go back.
- Triangle: show or hide controller help.
- PS button: open the system menu; use Quit Game to exit.

## Current build

Version 0.1.0 provides a native Tiny3D-rendered XMB-inspired interface and local navigation. Store browsing, network access, package installation, firmware/model identification, and external source importing are not implemented yet.

The app reports only what it can actually know: that it is running as a PSL1GHT homebrew application. It does not enable homebrew on retail firmware, install HEN/CFW, modify firmware, or bypass console security.

## Build

The build requires the PS3DEV/PSL1GHT toolchain and Tiny3D. See [the project build guide](../../docs/BUILDING.md).
