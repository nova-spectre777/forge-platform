from __future__ import annotations
from .models import MigrationTask

class DagError(ValueError): pass

def validate(tasks: list[MigrationTask]) -> list[str]:
    ids = {t.id for t in tasks}
    if len(ids) != len(tasks): raise DagError("duplicate task id")
    for t in tasks:
        missing=[d for d in t.depends_on if d not in ids]
        if missing: raise DagError(f"task {t.id} has missing dependencies: {missing}")
    indegree={t.id:0 for t in tasks}; children={t.id:[] for t in tasks}
    for t in tasks:
        for d in t.depends_on:
            indegree[t.id]+=1; children[d].append(t.id)
    ready=sorted([k for k,v in indegree.items() if v==0]); order=[]
    while ready:
        cur=ready.pop(0); order.append(cur)
        for child in sorted(children[cur]):
            indegree[child]-=1
            if indegree[child]==0:
                ready.append(child); ready.sort()
    if len(order)!=len(tasks): raise DagError("migration plan contains a cycle")
    return order
