/* Browser-only Guided storage. Never opens or modifies Full recovery. */
(function(root){
"use strict";
const key="paegle-questionnaire-guided-progress-v1";
const record=x=>x!==null&&typeof x==="object"&&!Array.isArray(x);
root.GuidedDevice=function (bank,engine,languages) {
 let storage=null,raw=null,error=false;
 try{
  if(window.location.origin==="https://questionnaire.paegle.dev"){
   storage=window.localStorage;raw=storage.getItem(key);
  }
 }catch{storage=null;error=true;}
 const preferenceKey="paegle-questionnaire-guided-autosave-v1";
 // Inherit an existing opt-out without ever opening the old answer record.
 function savingEnabled(){
  if(!storage)return false;
  try{
   const setting=storage.getItem(preferenceKey)??storage.getItem("paegle-questionnaire-autosave-v1");
   return setting===null||setting==="on";
  }catch{error=true;return false;}
 }
 const by=new Map(bank.groups.flatMap(g=>g.questions).map(q=>[q.id,q]));
 const modules=new Set(bank.modules);
 const fields=new Set(Object.keys(bank.ui.en.medicine.fields));
 function decode(serialized){
  if(typeof serialized!=="string"||serialized.length>500000)return null;
  try{
   const s=JSON.parse(serialized);
   if(!record(s)||s.version!==2||!languages.includes(s.lang)||!record(s.answers)||!record(s.draftAnswers)||!record(s.depth)||!record(s.seen))return null;
   const answers=Object.create(null),draftAnswers=Object.create(null),depth=Object.create(null),seen=Object.create(null);
   for(const [source,target] of [[s.answers,answers],[s.draftAnswers,draftAnswers]])for(const [id,r] of Object.entries(source)){
    const q=by.get(id);
    if(!q||!record(r)||(target===draftAnswers&&(Object.hasOwn(answers,id)||r.kind==="skip")))return null;
    if(r.kind==="skip"||r.kind==="decline")target[id]={kind:r.kind};
    else if(r.kind==="choice"&&q.type==="choice"&&engine.codesValid(q,r.codes)){
     target[id]={kind:"choice",codes:r.codes};
     if(r.thoughtHistory!==undefined){
      if(id!=="M06_01"||r.codes[0]!=="A"||!["never","past-only"].includes(r.thoughtHistory))return null;
      target[id].thoughtHistory=r.thoughtHistory;
     }
    }else if(r.kind==="shortText"&&q.type==="shortText"&&typeof r.value==="string"&&r.value.length<=200){
     target[id]={kind:r.kind,value:r.value};
    }else if(r.kind==="medicineList"&&q.type==="medicineList"&&Array.isArray(r.entries)&&r.entries.length<=12&&r.entries.every(e=>
     record(e)&&Object.entries(e).every(([f,v])=>fields.has(f)&&typeof v==="string"&&v.length<=200))){
     target[id]={kind:r.kind,entries:r.entries};
    }else return null;
   }
   for(const [m,v] of Object.entries(s.depth)){if(!modules.has(m)||typeof v!=="boolean")return null;depth[m]=v;}
   for(const [id,v] of Object.entries(s.seen)){if(!by.has(id)||v!==true)return null;seen[id]=true;}
   if(!Object.keys(answers).length)return null;
   const state={mode:"guided",answers,draftAnswers,depth,seen},path=engine.steps(bank,state);
   const eligible=new Set(path.filter(p=>p.kind==="question").map(p=>p.id));
   if(Object.keys(answers).some(id=>!eligible.has(id)))return null;
   if(s.current===null){
    if(path.some(p=>p.kind==="question"?!Object.hasOwn(answers,p.id):!Object.hasOwn(depth,p.module)))return null;
   }else if(typeof s.current!=="string"||!path.some(p=>p.id===s.current))return null;
   return {state,lang:s.lang,current:s.current};
  }catch{return null;}
 }
 function replace(value){
  if(!storage)return false;
  try{
   if(storage.getItem(key)!==raw){error=true;return false;}
   if(value===null)storage.removeItem(key);else storage.setItem(key,value);
   raw=value;error=false;return true;
  }catch{error=true;return false;}
 }
 return {
  available:()=>!!storage,
  enabled:savingEnabled,
  setEnabled:value=>{
   if(!storage)return false;
   try{
    if(storage.getItem(key)!==raw){error=true;return false;}
    if(value)storage.setItem(preferenceKey,"on");
    else {storage.setItem(preferenceKey,"off");storage.removeItem(key);raw=null;}
    error=false;return true;
   }catch{error=true;return false;}
  }, hasRaw:()=>raw!==null, failed:()=>error||(raw!==null&&!decode(raw)),
  resume:()=>{
   try{if(!savingEnabled())return null;if(storage.getItem(key)!==raw){error=true;return null;}return decode(raw);}
   catch{error=true;return null;}
  },
  save:(state,lang,current)=>{
   if(!storage||!Object.keys(state.answers).length)return;
   if(!savingEnabled())return;
   const json=JSON.stringify({version:2,lang,current,answers:state.answers,draftAnswers:state.draftAnswers??{},depth:state.depth,seen:state.seen??{}});
   if(!decode(json)){error=true;return;}
   if(json!==raw)replace(json);
  },
  remove:()=>replace(null),
 };
};
})(globalThis);
