# PS3 native Store and Sources

The XMB Store and Sources sections consume generated_store.h. The generator is run automatically by the PS3 Makefile before compilation. It is generated
from catalog/index.json, each referenced package manifest, and sources/index.json.

The native UI is a read-only catalog browser. It displays package metadata and
whether a downloadable artifact plus SHA-256 is declared. It does not download,
install, or launch packages. The source registry displays enabled/status/import
policy; it does not contact third-party services.

Regenerate with:

    python3 tools/store/generate_native_catalog.py
    python3 tools/store/generate_native_catalog.py --check

Only PSElephant-format sources marked enabled and active may be considered for
future import support. Legacy HEN-dependent store profiles remain reference-only.
