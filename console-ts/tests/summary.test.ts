import { test } from "node:test";
import assert from "node:assert/strict";
import { summarize } from "../src/summary";
import { MigrationPlan } from "../src/types";
const p:MigrationPlan={goal:"Modernize",repository:{root:".",files:10,languages:{Python:7,TypeScript:3},build_systems:["pyproject"],signals:[]},tasks:[{id:"a",title:"A",subsystem:"x",depends_on:[],risk:.2,capability:"analysis",verification:[],rationale:""}],risk_score:.2,verification:[],warnings:[]};
test("summary is useful",()=>{const s=summarize(p); assert.ok(s.includes("10 files")); assert.ok(s.includes("Python:7"));});
