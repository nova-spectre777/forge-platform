<div align="center">

# FORGE
### Polyglot Repository Modernization Engine

**Analyze legacy repositories, design migration DAGs, schedule isolated work, and verify modernization plans across a multi-language control plane.**

</div>

FORGE is an experimental open-source platform for **large-scale repository transformation**. Instead of letting an agent blindly rewrite a codebase, FORGE separates modernization into inspectable stages: repository analysis, migration planning, dependency ordering, worker scheduling, review evidence, and verification.

> **Status:** v0.1 foundation. FORGE currently produces deterministic analysis and migration plans. It does not silently rewrite or deploy user repositories.

## Why polyglot?

FORGE intentionally uses different languages for different responsibilities:

| Layer | Language | Responsibility |
|---|---|---|
| **Forge Core** | C++20 | Fast repository scanning, language/build detection, structural metrics |
| **Forge Control** | Go | Worker registry, job scheduling, HTTP control plane |
| **Forge Planner** | Python 3.11+ | Migration rules, dependency DAGs, risk scoring, verification plans |
| **Forge Console** | TypeScript | Plan visualization, job summaries, browser/operator UI |
| **Forge Plugin SDK** | Java 21 | JVM/framework modernization plugins and audits |

## What it can model

```text
legacy repository
      │
      ▼
 C++ scanner
      │ repository manifest
      ▼
Python planner
      │ migration DAG + risks + verification
      ▼
 Go control plane
      │ scheduled isolated jobs
      ▼
TypeScript console
      │
      ▼
reviewable modernization program
```

Example targets:

- Flask → FastAPI migration
- JavaScript → TypeScript adoption
- dependency/runtime upgrades
- monolith decomposition preparation
- containerization readiness
- test coverage expansion
- CI modernization
- API compatibility planning
- repository structure cleanup

## Quick start

### Full verification

```bash
./scripts/check_all.sh
```

### C++ scanner

```bash
cmake -S core-cpp -B core-cpp/build
cmake --build core-cpp/build
./core-cpp/build/forge-scan .
```

### Python planner

```bash
PYTHONPATH=planner-python python3 -m forge_planner.cli plan . --goal "Migrate legacy services safely"
```

### Go control plane

```bash
cd control-go
go test ./...
go run ./cmd/forge-control
```

### TypeScript console

```bash
cd console-ts
npm run build
npm test
```

## Design rules

1. **Plan before mutation.** Generated changes are represented as tasks and evidence requirements first.
2. **No hidden execution.** The default path does not run arbitrary repository commands.
3. **Language boundaries are contracts.** Components communicate through documented JSON structures.
4. **Migration steps form a DAG.** Dependency order is explicit and cycle-checked.
5. **Every risky change needs verification.** Tests, compatibility checks, or manual review become part of the plan.
6. **Workers are capability-scoped.** The Go scheduler matches jobs to declared worker capabilities.
7. **Local-first core.** No paid APIs are required to run or test the foundation.

## Repository layout

```text
core-cpp/         C++20 analyzer
control-go/       Go scheduler + HTTP service
planner-python/   Python migration planner
console-ts/       TypeScript operator console
plugin-java/      Java 21 plugin SDK
contracts/        cross-language JSON contracts
examples/         sample manifests and plans
docs/             architecture, threat model, roadmap
scripts/          repo-wide verification
```

## Roadmap

See [`docs/ROADMAP.md`](docs/ROADMAP.md).

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). FORGE is especially suitable for contributors who want to work on compilers/static analysis, Git internals, code transformation, distributed workers, or visualization.
