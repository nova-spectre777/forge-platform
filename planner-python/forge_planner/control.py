from __future__ import annotations
import json
import urllib.request
from .models import MigrationPlan

def submit_plan(plan: MigrationPlan, endpoint: str) -> list[dict]:
    jobs=[]
    for task in plan.tasks:
        body=json.dumps({"name":task.title,"capability":task.capability,"risk":task.risk,"metadata":{"task_id":task.id,"depends_on":task.depends_on}}).encode()
        req=urllib.request.Request(endpoint.rstrip("/")+"/jobs", data=body, headers={"content-type":"application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=5) as resp:
            jobs.append(json.loads(resp.read().decode()))
    return jobs
