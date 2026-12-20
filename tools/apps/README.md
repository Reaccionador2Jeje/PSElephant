# PSElephant application manager

The application manager uses the package catalog as its source of installable application metadata and a separate local inventory as its source of installed-state information.

The PS3-side inventory and launch/uninstall backend are not implemented yet. Do not infer that a catalog entry is installed, and do not show launch or uninstall actions until the console backend has positively identified the application and confirmed the operation is supported.

Expected inventory fields for the future PS3 backend:

- package ID;
- installed version;
- installation location;
- entry point;
- detected state (installed, missing, invalid);
- whether launch/uninstall is supported by the current runtime.

This separation prevents a store listing from being mistaken for an installed application.
