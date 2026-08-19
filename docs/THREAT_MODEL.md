# Threat Model

Primary risks:

- malicious repository files or build scripts
- path traversal / symlink escape
- generated command injection
- worker impersonation
- artifact tampering
- credential exposure
- unsafe automated rewrites
- migration plans that silently break public APIs

v0.1 mitigates these by keeping analysis/planning offline, making jobs declarative, using explicit capability matching, and requiring future mutation adapters to remain separate from the core planner.
