"""Audit frequency display across the full bank and all four locales."""
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"tools"))
import build_questionnaire as build

d=build.build_bundle()
assert len(d["ui"])==4
runner=r"""
const assert=require("node:assert/strict");
const fs=require("node:fs");
require("./src/app/screens/question.js");
const data=JSON.parse(fs.readFileSync(0,"utf8"));
const all=data.groups.flatMap(g=>g.questions);
assert.equal(all.length,718);
const snapshot=JSON.stringify(all), codes="ABCDE".split("");
const norm=s=>String(s??"").toLowerCase().replace(/[–−]/g,"-");
const family=q=>{
  if(q.type!=="choice"||q.multi||data.presentation.questions[q.id]?.support)return null;
  if(["M10_22","M10_23","M10_24"].includes(q.id))return null;
  const t=q.translations.en,last=norm(t.choices.E);
  if(t.time==="The past 28 days."&&last==="on 21-28 days")return "28";
  if(t.time==="Over the past 2 weeks."&&last==="on 12-14 days")return "14";
  if(t.time==="The past 7 days."&&last==="on all 7 days")return "7";
  if(t.time==="The last 3 months."&&/^(on )?5-7 days per week$/.test(last))return "Week";
  return null;
};
const impactIds=new Set(["M23_01","M23_02","M23_03","M23_04","M23_05","M16_12","M11_14","M12_12","M46_06","M22_12","M21_12","M18_12"]);
const escape=x=>String(x??"").replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;");
for(const [lang,ui] of Object.entries(data.ui)){
 const result={28:0,14:0,7:0,Week:0};
 let impactCount=0;
 for(const q of all){
  const t=q.translations[lang],state={lang,feedback:{},feedbackOpen:false,draft:{codes:[],value:""}};
  const out=globalThis.QuestionnaireScreens.question({q,state,ui,queue:[q],group:"Test",escape,label:x=>escape(ui[x]??x),btn:()=>"",renderFeedback:()=>"",renderMedicine:()=>""});
  const tag=out.match(/data-frequency-estimate="([^"]+)"/)?.[1]??null;
  assert.equal(tag,family(q),q.id+" "+lang);
  if(q.type==="choice"||!["shortText","medicineList"].includes(q.type)){
    assert.deepEqual([...out.matchAll(/name="answer" value="([^"]+)"/g)].map(m=>m[1]),q.choiceCodes,q.id+" "+lang+" choice codes");
  }
  const isImpact=impactIds.has(q.id);
  const marker="<p class=\"muted\">"+escape(ui.recallMonth28)+"</p>";
  assert.equal(out.includes(marker),tag==="28"||isImpact,q.id+" "+lang+" month label");
  if(isImpact){
   impactCount++;
   assert.equal(tag,null,q.id+" "+lang+" not frequency");
   assert.ok(!data.presentation.questions[q.id]?.support);
   for(const [i,key] of codes.entries())assert.ok(out.includes("<span>"+escape(t.choices[key].replace(/\.$/,"")+". "+ui.impactExamples[i])+"</span>"),q.id+" "+lang+" impact "+key);
   for(const key of q.choiceCodes.slice(5))assert.ok(out.includes("<span>"+escape(t.choices[key])+"</span>"),q.id+" "+lang+" exception "+key);
  }
  if(!tag)continue;
  for(const label of ui["frequency"+tag]){
   assert.match(label,/\. .+\.$/);
   assert.ok(out.includes("<span>"+escape(label)+"</span>"),q.id+" "+lang+" inline sentence");
  }
  result[tag]++;
  const details=out.match(/<details class="frequency-ranges">([\s\S]*?)<\/details>/)[1];
  for(const key of codes)assert.ok(details.includes(escape(t.choices[key])),q.id+" "+lang+" original bin "+key);
  for(const key of q.choiceCodes.slice(5))assert.ok(out.includes("<span>"+escape(t.choices[key])+"</span>"),q.id+" "+lang+" exception "+key);
 }
 assert.equal(impactCount,12);
 assert.deepEqual(result,{28:36,14:1,7:1,Week:2});
}
assert.equal(JSON.stringify(all),snapshot,"rendering mutated the question bank");
console.log("PASS: 718 questions × four locales; 40 frequency and 12 impact scales; original bins and codes preserved.");
"""
subprocess.run(["node","-e",runner],input=json.dumps(d,ensure_ascii=False),text=True,cwd=ROOT,check=True)
