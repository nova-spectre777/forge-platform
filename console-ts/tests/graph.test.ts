import { test } from "node:test";
import assert from "node:assert/strict";
import { waves, criticalTasks } from "../src/graph";
import { MigrationPlan } from "../src/types";
const plan: MigrationPlan={goal:"x",repository:{root:".",files:2,languages:{JavaScript:2},build_systems:[],signals:[]},risk_score:.4,verification:[],warnings:[],tasks:[
{id:"a",title:"A",subsystem:"x",depends_on:[],risk:.1,capability:"general",verification:[],rationale:""},
{id:"b",title:"B",subsystem:"x",depends_on:["a"],risk:.8,capability:"typescript",verification:[],rationale:""},
{id:"c",title:"C",subsystem:"x",depends_on:["a"],risk:.2,capability:"testing",verification:[],rationale:""}
]};
test("builds dependency waves",()=>{const w=waves(plan); assert.equal(w.length,2); assert.deepEqual(w[1].map(x=>x.id),["b","c"]);});
test("finds critical tasks",()=>{assert.deepEqual(criticalTasks(plan,.5).map(x=>x.id),["b"]);});
