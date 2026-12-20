# Building

## Prerequisites

Use a Linux x86_64 development environment with the PS3DEV toolchain and PSL1GHT installed. Follow the upstream instructions:

- https://github.com/ps3dev/ps3dev
- https://github.com/ps3dev/PSL1GHT
- https://github.com/wargio/Tiny3D

Set the toolchain environment:

```sh
export PS3DEV=/usr/local/ps3dev
export PSL1GHT="$PS3DEV"
export PATH="$PATH:$PS3DEV/bin:$PS3DEV/ppu/bin:$PS3DEV/spu/bin"
```

Check that `ppu-gcc` is available:

```sh
ppu-gcc --version
```

## Build Tiny3D

Enable PSElephant uses Tiny3D for RSX graphics and its XMB-style interface. Build and install the Tiny3D library into the toolchain's `PORTLIBS`:

```sh
git clone https://github.com/wargio/Tiny3D.git
make -C Tiny3D/lib install
```

The GitHub Actions workflow pins a specific Tiny3D commit for reproducible builds.

## Build Enable PSElephant

```sh
cd homebrew/enable-pselephant
make clean
make
```

The output is `EnablePSElephant.elf` and, when produced by the toolchain, `EnablePSElephant.self`. To create a PKG, run `make pkg`.

This is an ordinary homebrew application. It does not install HEN/CFW, modify firmware, or provide an independent retail-firmware entry point.

## Host-side tests

```sh
python3 -m unittest discover -s tests -v
python3 tools/manifest/validate.py catalog/packages/hello-atdev.json
python3 tools/catalog/validate.py
python3 tools/sources/validate.py
```

## CI

GitHub Actions runs the host-side validators and unit tests. The PS3 cross-build job builds the upstream PS3DEV container, checks out a pinned Tiny3D revision, builds Tiny3D, and compiles Enable PSElephant. Building the PS3 toolchain from source can take considerable time.
