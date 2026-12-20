# Compatibility and test matrix

## Policy

PSElephant's target is an independent homebrew ecosystem for PS3 FAT, Slim, and Super Slim. "Target" means an intended research scope, not a compatibility claim.

The project currently has no independent console entry point or stock-firmware installer. A normal PSL1GHT ELF/SELF/PKG is an application artifact and does not, by itself, enable homebrew on a retail console.

## Known test profile

| Field | Value | Evidence status |
|---|---|---|
| Family | Super Slim | User-reported |
| Model | CECH-4001B | User-reported |
| Firmware | 4.93 | User-reported |
| PSElephant independent install | Not available | Repository status |
| PSElephant runtime test | Not performed | No test report |

This profile is the first planned hardware test target. It is not evidence that the console can run PSElephant.

## Planned coverage

| Family | Model coverage | Status |
|---|---|---|
| FAT | All retail variants | Not tested |
| Slim | All retail variants | Not tested |
| Super Slim | All retail variants | Not tested |

## Evidence required before marking a combination supported

1. Exact model identifier and firmware version recorded.
2. Exact PSElephant release and artifact checksum recorded.
3. Test performed on the stated hardware, with logs and reproducible steps.
4. Installation, launch, normal operation, and recovery behavior checked.
5. Independent review of the test report.

Do not infer support for an entire console family from one model.

## Scope boundary

This document tracks compatibility and development evidence. It does not provide exploit instructions, firmware modification steps, or procedures for bypassing console security.
