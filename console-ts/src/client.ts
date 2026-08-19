export interface JobRequest {
  name: string;
  capability: string;
  risk: number;
  metadata?: Record<string, unknown>;
}
export interface JobResponse extends JobRequest {
  id: string;
  status: string;
  worker_id?: string;
}
export class ForgeControlClient {
  constructor(private readonly baseUrl: string) {}
  async health(): Promise<boolean> {
    const r = await fetch(`${this.baseUrl.replace(/\/$/,"")}/health`);
    if (!r.ok) return false;
    const data = await r.json() as {ok?: boolean};
    return data.ok === true;
  }
  async createJob(job: JobRequest): Promise<JobResponse> {
    const r = await fetch(`${this.baseUrl.replace(/\/$/,"")}/jobs`, {method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(job)});
    if (!r.ok) throw new Error(`control plane returned ${r.status}`);
    return await r.json() as JobResponse;
  }
}
