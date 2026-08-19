from __future__ import annotations
from dataclasses import dataclass
from .models import RepositoryManifest, MigrationTask

@dataclass(frozen=True, slots=True)
class Rule:
    name: str
    def applies(self, manifest: RepositoryManifest, goal: str) -> bool:
        raise NotImplementedError
    def tasks(self, manifest: RepositoryManifest, goal: str) -> list[MigrationTask]:
        raise NotImplementedError

class BaselineRule(Rule):
    def __init__(self): super().__init__("baseline")
    def applies(self, manifest, goal): return True
    def tasks(self, manifest, goal):
        return [
            MigrationTask("inventory", "Freeze repository inventory and public interfaces", "analysis", risk=0.1, capability="analysis", verification=["manifest generated", "public entrypoints listed"], rationale="Modernization needs a stable baseline."),
            MigrationTask("tests", "Establish verification baseline", "quality", depends_on=["inventory"], risk=0.2, capability="testing", verification=["existing tests recorded", "smoke commands documented"], rationale="Changes need evidence against current behavior."),
        ]

class TypeScriptRule(Rule):
    def __init__(self): super().__init__("typescript")
    def applies(self, m, goal): return "migration:typescript-candidate" in m.signals or (m.languages.get("JavaScript",0)>0 and "typescript" in goal.lower())
    def tasks(self, m, goal):
        return [
            MigrationTask("ts-config", "Introduce TypeScript configuration without changing runtime behavior", "frontend", ["tests"], 0.25, "typescript", ["tsc --noEmit passes on migrated scope"], "Creates a compiler boundary first."),
            MigrationTask("ts-waves", "Migrate JavaScript modules in dependency waves", "frontend", ["ts-config"], 0.45, "typescript", ["typecheck passes", "runtime smoke tests pass"], "Wave migration reduces blast radius."),
        ]

class ContainerRule(Rule):
    def __init__(self): super().__init__("container")
    def applies(self, m, goal): return "container:missing-dockerfile" in m.signals or "container" in goal.lower()
    def tasks(self, m, goal):
        return [MigrationTask("container", "Create reproducible container build plan", "platform", ["tests"], 0.3, "containers", ["image builds", "health command runs"], "A reproducible runtime simplifies later verification.")]

class CIRule(Rule):
    def __init__(self): super().__init__("ci")
    def applies(self, m, goal): return "ci:missing-github-actions" in m.signals or "ci" in goal.lower()
    def tasks(self, m, goal):
        return [MigrationTask("ci", "Add CI verification matrix", "platform", ["tests"], 0.2, "ci", ["clean checkout test passes"], "CI turns local evidence into repeatable evidence.")]

class FlaskFastAPIRule(Rule):
    def __init__(self): super().__init__("flask-fastapi")
    def applies(self, m, goal): return "framework:flask" in m.signals and ("fastapi" in goal.lower() or "modern" in goal.lower())
    def tasks(self, m, goal):
        return [
            MigrationTask("api-contract", "Capture current Flask routes and response contracts", "backend", ["inventory"], 0.25, "python", ["route inventory reviewed"], "Behavior should be frozen before framework changes."),
            MigrationTask("fastapi-shell", "Introduce FastAPI application shell beside Flask", "backend", ["api-contract","tests"], 0.4, "python", ["both apps boot", "shared config tests pass"], "Parallel shell enables strangler migration."),
            MigrationTask("fastapi-waves", "Move endpoints to FastAPI in compatibility waves", "backend", ["fastapi-shell"], 0.6, "python", ["contract tests pass", "error semantics compared"], "Endpoint waves keep rollback practical."),
        ]

def default_rules() -> list[Rule]:
    return [BaselineRule(), TypeScriptRule(), ContainerRule(), CIRule(), FlaskFastAPIRule()]
