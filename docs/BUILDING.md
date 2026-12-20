# Building

## Prerequisites

Use a Linux x86_64 development environment with the PS3DEV toolchain and PSL1GHT installed. Follow the current upstream instructions at:

- https://github.com/ps3dev/ps3dev
- https://github.com/ps3dev/PSL1GHT

Set:

```sh
export PS3DEV=/usr/local/ps3dev
export PSL1GHT="$PS3DEV"
export PATH="$PATH:$PS3DEV/bin:$PS3DEV/ppu/bin:$PS3DEV/spu/bin"
```

Check that `ppu-gcc` is available:

```sh
ppu-gcc --version
```

## Build

```sh
cd homebrew/hello-world
make clean
make
```

The Makefile follows the structure used by PSL1GHT's own sample applications. It expects `PSL1GHT` to point to the installed SDK.

## Host-side tests

```sh
python3 -m unittest discover -s tests -v
python3 tools/manifest/validate.py catalog/packages/hello-atdev.json
```

## CI

GitHub Actions runs host-side tests on pushes and pull requests. The PS3 cross-build job builds the upstream `ps3dev/ps3dev-docker` image, then compiles the sample inside it. Building the toolchain from source can take considerable time; the workflow has a long job timeout for that reason.
