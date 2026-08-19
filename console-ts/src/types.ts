export interface RepositoryManifest {
  root: string;
  files: number;
  directories?: number;
  total_bytes?: number;
  languages: Record<string, number>;
  build_systems: string[];
  signals: string[];
}

export interface MigrationTask {
  id: string;
  title: string;
  subsystem: string;
  depends_on: string[];
  risk: number;
  capability: string;
  verification: string[];
  rationale: string;
}

export interface MigrationPlan {
  goal: string;
  repository: RepositoryManifest;
  tasks: MigrationTask[];
  risk_score: number;
  verification: string[];
  warnings: string[];
}
