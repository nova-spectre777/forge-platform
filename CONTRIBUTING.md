# Contributing to FORGE

FORGE is intentionally polyglot. Keep changes scoped to one layer unless the contract itself needs to change.

## Verification

Run:

```bash
./scripts/check_all.sh
```

## Useful contribution areas

- deeper C++ static analysis and dependency extraction
- migration rules and verification strategies in Python
- worker leases, persistence and cancellation in Go
- graph visualization and operator workflows in TypeScript
- Git worktree/container execution adapters
- language-specific codemod integrations
- contract fuzzing and cross-language compatibility tests

## Safety

Do not add automatic destructive rewrites to the default workflow. Mutation/execution adapters must be explicit, scoped, reviewable and testable.
