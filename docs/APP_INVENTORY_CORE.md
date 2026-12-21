# Native application inventory core

The portable C11 core now includes a bounded application registry intended for the
PS3 XMB and future platform adapters.

## Data model

Each record stores a reverse-domain package ID, display name, semantic version,
relative install path and enabled/disabled state. The inventory holds at most
32 records. String lengths are fixed at compile time so callers do not need
dynamic allocation.

## API

- `pse_apps_init`: initialize an empty inventory.
- `pse_apps_add`: validate and register a record; duplicate IDs are rejected.
- `pse_apps_find`: locate a record by package ID.
- `pse_apps_set_enabled`: change its enabled state.
- `pse_apps_remove`: remove the record from the in-memory registry.
- `pse_app_id_is_valid` / `pse_app_path_is_safe`: reusable input validation.
- `pse_apps_is_valid`: validate the complete inventory and uniqueness constraints.

## Important boundaries

This is an in-memory portable data model, not yet a PS3 persistent database.
It does not scan the console drive, install or delete files, launch executables,
or claim that a registered record is physically installed. Removing a record
changes only the inventory structure. A platform-specific storage adapter and
a tested package installation transaction are separate milestones.

The path validator rejects absolute paths, traversal segments, empty segments,
backslashes and drive prefixes. IDs are lowercase reverse-domain identifiers.
