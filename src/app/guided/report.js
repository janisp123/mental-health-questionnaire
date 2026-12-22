/* Candidate integration adapter: project guided answers into the existing official report renderer. */
(function(root){
"use strict";
// Shared question wording for the Guided screen and the report. Codes are unchanged.
const thoughtCopy={
 en:["Do you have thoughts of suicide now, or have you had them in the past?","No, never","Not right now, but I’ve had these thoughts before.","Yes, right now"],
 lv:["Vai Jums pašlaik ir vai agrāk ir bijušas domas par pašnāvību?","Nē, nekad","Šobrīd nē, bet agrāk man ir bijušas šādas domas.","Jā, šobrīd"],
 ru:["Есть ли у Вас сейчас мысли о самоубийстве или возникали ли они раньше?","Нет, никогда","Сейчас нет, но раньше у меня были такие мысли.","Да, прямо сейчас"],
 uk:["Чи є у Вас зараз думки про самогубство або чи виникали вони раніше?","Ні, ніколи","Зараз ні, але раніше в мене були такі думки.","Так, просто зараз"]
};
const thoughtPrompt=locale=>thoughtCopy[locale];
const historyLabels={
 en:{never:"No current or past thoughts of suicide reported.", "past-only":"No current thoughts of suicide; reports having had them in the past."},
 lv:{never:"Persona norāda, ka ne tagad, ne agrāk nav bijis domu par pašnāvību.", "past-only":"Persona norāda, ka šobrīd domu par pašnāvību nav, bet agrāk tās ir bijušas."},
 ru:{never:"Сообщает об отсутствии мыслей о самоубийстве сейчас и в прошлом.", "past-only":"Сообщает, что сейчас мыслей о самоубийстве нет, но раньше они были."},
 uk:{never:"Не повідомляє про думки про самогубство зараз або в минулому.", "past-only":"Зараз думок про самогубство немає; повідомляє, що вони були раніше."}
};
const refusal={en:"Prefer not to answer",lv:"Nevēlos atbildēt",ru:"Предпочитаю не отвечать",uk:"Не хочу відповідати"};
function make(engine,bank,official,state,locale){
 const officialById=new Map((official.groups??bank.groups).flatMap(g=>g.questions).map(q=>[q.id,q]));
 const outcomes=engine.outcome(bank,state), questions=[], answers={};
 for(const step of engine.steps(bank,state)){
  if(step.kind!=="question"||!["answered","declined"].includes(outcomes[step.id]))continue;
  const {id,q}=step, record=state.answers[id], officialQ=officialById.get(id);
  if(!officialQ)throw Error("Question not present in the official report: "+id);
  const old=officialQ.translations[locale], shown=q.translations[locale];
  const history=id==="M06_01"&&record.codes?.length===1&&record.codes[0]==="A"&&
   historyLabels[locale]?.[record.thoughtHistory];
  const prompt=id==="M06_01"?thoughtPrompt(locale):null;
  const t=prompt?{...old,...shown,title:prompt[0],time:"",
   choices:{...shown.choices,B:prompt[3],...(history?{A:history}:{})}}:{...old,...shown};
  questions.push({...officialQ,translations:{...officialQ.translations,[locale]:t}});
  if(record.kind==="decline"){
   // Explicit refusal outside a coded scale. Do not invent a response code or score.
   answers[id]={kind:"text",value:refusal[locale]};
  }else if(record.kind==="choice"){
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
root.GuidedReleaseReport={make,thoughtPrompt};
})(globalThis);
