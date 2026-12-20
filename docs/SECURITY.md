# Security policy

PSElephant is intended for lawful homebrew development and software distribution.

- Do not submit firmware modifications, exploit code, unauthorized access mechanisms, or code that disables console security.
- Do not distribute copyrighted games, proprietary SDK files, console firmware, or other material without permission.
- Package metadata is untrusted input. Validate it before processing.
- Never treat a package name, URL, or catalog description as trusted code.
- Future installation functionality must reject path traversal, verify file digests and publisher signatures, and avoid overwriting files outside the application's own data directory.
- Report security issues privately to the repository maintainers rather than publishing details before a fix is available.
