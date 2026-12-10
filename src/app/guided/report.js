/* Candidate integration adapter: project guided answers into the existing official report renderer. */
(function(root){
"use strict";
const historyLabels={
 en:{never:"No current or past thoughts of suicide reported.", "past-only":"No current thoughts of suicide; reports having had them in the past."},
 lv:{never:"Pašnāvības domas netiek norādītas ne šobrīd, ne pagātnē.", "past-only":"Šobrīd pašnāvības domas netiek norādītas; tās ir bijušas agrāk."},
 ru:{never:"Сообщает об отсутствии мыслей о самоубийстве сейчас и в прошлом.", "past-only":"Сейчас мыслей о самоубийстве нет; сообщает, что они были раньше."},
 uk:{never:"Не повідомляє про думки про самогубство зараз або в минулому.", "past-only":"Зараз думок про самогубство немає; повідомляє, що вони були раніше."}
};
function make(engine,bank,official,state,locale){
 const officialById=new Map((official.groups??bank.groups).flatMap(g=>g.questions).map(q=>[q.id,q]));
 const outcomes=engine.outcome(bank,state), questions=[], answers={};
 for(const step of engine.steps(bank,state)){
  if(step.kind!=="question"||outcomes[step.id]!=="answered")continue;
  const {id,q}=step, record=state.answers[id], officialQ=officialById.get(id);
  if(!officialQ)throw Error("Question not present in the official report: "+id);
  const old=officialQ.translations[locale], shown=q.translations[locale];
  const history=id==="M06_01"&&record.codes?.length===1&&record.codes[0]==="A"&&
   historyLabels[locale]?.[record.thoughtHistory];
  const t={...old,...shown,choices:history?{...shown.choices,A:history}:shown.choices};
  questions.push({...officialQ,translations:{...officialQ.translations,[locale]:t}});
  if(record.kind==="choice"){
   if(!engine.codesValid(q,record.codes))throw Error("Invalid guided answer: "+id);
   answers[id]={kind:"choice",codes:[...record.codes]};
  }else if(record.kind==="shortText"||record.kind==="text")answers[id]={kind:"text",value:record.value};
  else if(record.kind==="medicineList"||record.kind==="medicine"){
   const notes=[];
   const records=(record.entries??record.records??[]).map((entry,i)=>{
    const clone={...entry}, medicine=official.ui[locale].medicine;
    for(const [key,allowed] of [["status",medicine.status],["benefit",medicine.benefits]]){
     if(clone[key]&&!Object.hasOwn(allowed,clone[key])){notes.push(`${medicine.entry} ${i+1}, ${medicine.fields[key]}: ${clone[key]}`);delete clone[key];}
    }
    return clone;
   });
   answers[id]={kind:"medicine",records,discussion:[record.discussion,...notes].filter(Boolean).join("\n")};
  }else throw Error("Unsupported guided answer: "+id);
 }
 // New private preview codes are not clinical levels; keep the reviewed sort policy unchanged for older codes.
 let presentation=official.presentation;
 const panic=answers.M04_01;
 const priority=presentation.reportPriority;
 if(priority&&panic?.codes.includes("F")){
  const qrule=priority.questions.M04_01;
  presentation={...presentation,reportPriority:{...priority,questions:{...priority.questions,M04_01:{...qrule,answers:{...qrule.answers,F:qrule.default}}}}};
 }
 return {questions,answers,presentation,outcomes};
}
root.GuidedReleaseReport={make};
})(globalThis);
