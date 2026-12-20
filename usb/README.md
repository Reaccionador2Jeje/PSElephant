# PSElephant USB installer

This folder documents the manual USB distribution layout. The release workflow publishes the actual `PSElephant.pkg`; it is not committed here because generated binaries must come from a successful, reproducible build.

## Prepare the USB drive

1. Back up the USB drive.
2. Use FAT32 if required by your PS3 environment.
3. Copy the unmodified `PSElephant.pkg` file to the root of the USB drive.
4. Connect it to the PS3.
5. On a console already running HEN or CFW, open its package manager and select the package for installation.

Do not extract the PKG and do not rename it. Verify the SHA-256 checksum against the value published with the GitHub Release.

## Important

This package does not install HEN or CFW and does not enable homebrew on an unsupported console. The user confirms installation on the console.
