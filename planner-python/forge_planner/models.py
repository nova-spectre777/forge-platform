from __future__ import annotations
from dataclasses import dataclass, field, asdict
from typing import Any

@dataclass(slots=True)
class RepositoryManifest:
    root: str
    files: int
    directories: int = 0
    total_bytes: int = 0
    languages: dict[str, int] = field(default_factory=dict)
    build_systems: list[str] = field(default_factory=list)
    signals: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "RepositoryManifest":
        return cls(
            root=str(data.get("root", "")),
            files=max(0, int(data.get("files", 0))),
            directories=max(0, int(data.get("directories", 0))),
            total_bytes=max(0, int(data.get("total_bytes", 0))),
            languages={str(k): max(0, int(v)) for k, v in dict(data.get("languages", {})).items()},
            build_systems=[str(x) for x in data.get("build_systems", [])],
            signals=[str(x) for x in data.get("signals", [])],
        )

@dataclass(slots=True)
class MigrationTask:
    id: str
    title: str
    subsystem: str
    depends_on: list[str] = field(default_factory=list)
    risk: float = 0.2
    capability: str = "general"
    verification: list[str] = field(default_factory=list)
    rationale: str = ""

@dataclass(slots=True)
class MigrationPlan:
    goal: str
    repository: RepositoryManifest
    tasks: list[MigrationTask]
    risk_score: float
    verification: list[str]
    warnings: list[str] = field(default_factory=list)

    def as_dict(self) -> dict[str, Any]:
        return {
            "goal": self.goal,
            "repository": asdict(self.repository),
            "tasks": [asdict(t) for t in self.tasks],
            "risk_score": round(self.risk_score, 3),
            "verification": self.verification,
            "warnings": self.warnings,
        }
