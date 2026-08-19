import { MigrationPlan, MigrationTask } from "./types";

export function waves(plan: MigrationPlan): MigrationTask[][] {
  const remaining = new Map(plan.tasks.map(t => [t.id, t]));
  const done = new Set<string>();
  const result: MigrationTask[][] = [];
  while (remaining.size > 0) {
    const wave = [...remaining.values()].filter(t => t.depends_on.every(d => done.has(d)));
    if (wave.length === 0) throw new Error("cyclic or missing dependencies");
    wave.sort((a,b) => a.id.localeCompare(b.id));
    result.push(wave);
    for (const task of wave) { done.add(task.id); remaining.delete(task.id); }
  }
  return result;
}

export function criticalTasks(plan: MigrationPlan, threshold = 0.5): MigrationTask[] {
  return plan.tasks.filter(t => t.risk >= threshold).sort((a,b) => b.risk - a.risk);
}
