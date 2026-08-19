# Security

FORGE is designed to inspect untrusted repositories and may eventually execute transformation tools. Treat repository content, build scripts and generated instructions as untrusted input.

The v0.1 default workflow performs analysis and planning only. Future execution adapters must isolate workspaces, restrict commands, avoid leaking credentials, and require explicit approval for destructive operations.
