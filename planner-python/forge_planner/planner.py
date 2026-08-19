from __future__ import annotations
from .models import RepositoryManifest, MigrationPlan
from .rules import default_rules, Rule
from .dag import validate

class Planner:
    def __init__(self, rules: list[Rule] | None = None):
        self.rules = rules or default_rules()

    def build(self, manifest: RepositoryManifest, goal: str) -> MigrationPlan:
        goal = goal.strip()
        if not goal: raise ValueError("goal must not be empty")
        tasks=[]
        for rule in self.rules:
            if rule.applies(manifest, goal): tasks.extend(rule.tasks(manifest, goal))
        order=validate(tasks)
        by_id={t.id:t for t in tasks}; tasks=[by_id[i] for i in order]
        risk = sum(t.risk for t in tasks)/max(1,len(tasks))
        language_factor=min(0.2, max(0,len(manifest.languages)-1)*0.025)
        size_factor=min(0.2, manifest.files/10000)
        risk=min(1.0, risk+language_factor+size_factor)
        verification=[]
        for t in tasks:
            for check in t.verification:
                if check not in verification: verification.append(check)
        warnings=[]
        if manifest.files>5000: warnings.append("large repository: use migration waves and bounded workspaces")
        if len(manifest.languages)>=5: warnings.append("polyglot repository: require language-specific reviewers")
        if not manifest.languages: warnings.append("no recognized source languages detected")
        return MigrationPlan(goal, manifest, tasks, risk, verification, warnings)
