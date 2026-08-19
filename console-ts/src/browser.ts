import { MigrationPlan } from "./types";
import { waves } from "./graph";

export function renderPlan(root: HTMLElement, plan: MigrationPlan): void {
  root.replaceChildren();
  const heading=document.createElement("h2"); heading.textContent=`Migration: ${plan.goal}`; root.appendChild(heading);
  const meta=document.createElement("p"); meta.textContent=`${plan.repository.files} files · risk ${Math.round(plan.risk_score*100)}%`; root.appendChild(meta);
  waves(plan).forEach((wave,index)=>{
    const section=document.createElement("section");
    const title=document.createElement("h3"); title.textContent=`Wave ${index+1}`; section.appendChild(title);
    for (const task of wave) {
      const article=document.createElement("article");
      article.dataset.risk=String(task.risk);
      article.innerHTML=`<strong>${escapeHtml(task.title)}</strong><br><small>${escapeHtml(task.capability)} · risk ${Math.round(task.risk*100)}%</small>`;
      section.appendChild(article);
    }
    root.appendChild(section);
  });
}
function escapeHtml(value:string):string { return value.replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c] ?? c)); }
