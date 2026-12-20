# PSElephant PS3 Games catalog

The public page at site/games.html reads catalog/games.json. This catalog is separate from the homebrew package registry in catalog/index.json.

## Scope

- Informational metadata for commercial PS3 titles: title, publisher, developer, year, genres and verified edition identifiers when available.
- Search and genre filtering in the browser.
- A user-maintained list stored locally by the browser. It is not a console filesystem scanner.
- No commercial game files, PKG/ISO images, license files, DLC, updates or unauthorized download links are hosted or indexed.

## Region identifiers

A region/product identifier must be verified against the exact edition before being added to regions. Leave regions empty and set region_status to not_verified otherwise. Do not infer an identifier from a title or publisher.

## Compatibility

A catalog entry is not a compatibility certification. Record console model, firmware, game edition, media type and reproducible test results separately before claiming compatibility.

## Validation

The JSON Schema is schemas/games-catalog.schema.json. The catalog uses availability: information_only so clients cannot mistake an informational entry for a downloadable package.
