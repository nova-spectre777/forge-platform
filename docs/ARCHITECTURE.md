# Architecture

FORGE separates analysis, planning, scheduling and visualization so no single runtime owns the entire modernization process.

```text
Repository
   │
   ▼
C++ Core ── manifest ──► Python Planner ── migration plan ──► Go Control
                                      │                         │
                                      └────────────┬────────────┘
                                                   ▼
                                            TypeScript Console
```

## Cross-language boundary

The stable integration surface is JSON, described in `contracts/`. Components can evolve internally without forcing another language to import its implementation details.

## Trust model

Repository files are untrusted input. Plans are data, not commands. Worker execution is out of scope for the default v0.1 runtime; the control plane schedules job descriptions only.
