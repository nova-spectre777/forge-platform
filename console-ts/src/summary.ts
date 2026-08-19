import { MigrationPlan } from "./types";
import { criticalTasks, waves } from "./graph";

export function summarize(plan: MigrationPlan): string {
  const langs = Object.entries(plan.repository.languages).sort((a,b)=>b[1]-a[1]).map(([k,v])=>`${k}:${v}`).join(", ") || "none";
  const risk = Math.round(plan.risk_score * 100);
  const waveCount = waves(plan).length;
  const critical = criticalTasks(plan).map(t=>t.id).join(", ") || "none";
  return [
    `FORGE migration plan`,
    `Goal: ${plan.goal}`,
    `Repository: ${plan.repository.files} files`,
    `Languages: ${langs}`,
    `Tasks: ${plan.tasks.length} across ${waveCount} waves`,
    `Risk: ${risk}%`,
    `Critical tasks: ${critical}`,
    `Warnings: ${plan.warnings.length ? plan.warnings.join(" | ") : "none"}`,
  ].join("\n");
}
