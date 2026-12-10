(function(root){
"use strict";
const indexes=new WeakMap();
function index(bank){
 if(indexes.has(bank))return indexes.get(bank);
 const by={},mod=Object.fromEntries(bank.modules.map(m=>[m,[]]));
 for(const q of bank.groups.flatMap(g=>g.questions)){by[q.id]=q;mod[q.sourceModule].push(q);}
 const core=new Set(bank.core);
 for(const q of Object.values(by))if(q.safetyRequired||bank.support[q.id]||bank.protected.includes(q.sourceModule)){
  for(let p=q;p&&!core.has(p.id);p=by[p.context?.id])core.add(p.id);
 }
 const order=[...new Set([...bank.protected,...bank.modules])];
 const out={by,mod,core,order};indexes.set(bank,out);return out;
}
function steps(bank,state){
 const {by,mod,core,order}=index(bank),path=[];
 const answers=state.answers;
 function visible(q){
  if(!q.context?.id)return true;
  const {id,showValues,hideValues}=q.context,parent=by[id];
  if(!parent||!visible(parent))return false;
  const answer=answers[id];
  if(answer?.kind!=="choice")return !Array.isArray(showValues);
  const x=new Set(answer.codes);
  return (!Array.isArray(showValues)||showValues.some(c=>x.has(c)))&&
   (!Array.isArray(hideValues)||!hideValues.some(c=>x.has(c)));
 }
 const push=(q,m)=>{if(visible(q))path.push({kind:"question",id:q.id,module:m,q});};
 const early=state.mode==="guided"?new Set(bank.earlySafety??[]):new Set();
 for(const m of order){
  const all=mod[m].filter(q=>!early.has(q.id));
  if(state.mode==="full"||bank.protected.includes(m)){
   for(const q of all)push(q,m);
   if(m==="06")for(const id of early){const q=by[id];if(q)push(q,q.sourceModule);}
   continue;
  }
  for(const q of all)if(core.has(q.id))push(q,m);
  const extra=all.filter(q=>!core.has(q.id));
  const signal=all.some(q=>core.has(q.id)&&visible(q)&&answers[q.id]?.codes?.some(c=>bank.topicSignals?.[q.id]?.includes(c)));
  if(signal&&extra.some(visible)){
   path.push({kind:"depth",id:"depth-"+m,module:m});
   if(state.depth[m]===true)for(const q of extra)push(q,m);
  }
 }
 return path;
}
function codesValid(q,codes){
 if(!Array.isArray(codes)||!codes.length||new Set(codes).size!==codes.length||codes.some(c=>!q.choiceCodes.includes(c)))return false;
 if(!q.multi&&codes.length!==1||q.maxChoices&&codes.length>q.maxChoices)return false;
 return !(codes.length>1&&codes.some(c=>(q.exclusive||"").includes(c)))&&
  !(q.incompatible||[]).some(([a,b])=>codes.includes(a)&&codes.includes(b));
}
function supportFor(bank,id,codes){
 const levels=codes.map(c=>bank.support[id]?.[c]);
 return levels.includes("emergency")?"emergency":levels.includes("support")?"support":null;
}
function outcome(bank,state){
 const ids=path=>new Set(path.filter(x=>x.kind==="question").map(x=>x.id));
 const shown=ids(steps(bank,state));
 const expanded={...state.depth};
 for(const [m,value] of Object.entries(expanded))if(value===false)expanded[m]=true;
 const possible=ids(steps(bank,{...state,depth:expanded}));
 return Object.fromEntries(Object.values(index(bank).by).map(q=>{
  const a=state.answers[q.id];
  if(!shown.has(q.id)){
   const declined=state.mode==="guided"&&state.depth[q.sourceModule]===false&&possible.has(q.id);
   return [q.id,declined?"follow-up-declined":"not-asked"];
  }
  if(!a)return [q.id,state.seen?.[q.id]?"unanswered":"not-asked"];
  const refused=a.kind==="skip"||(a.kind==="choice"&&a.codes.length>0&&a.codes.every(c=>q.answerStatus?.[c]==="refused"));
  return [q.id,refused?"declined":"answered"];
 }));
}
const api={steps,codesValid,supportFor,outcome};
if(typeof module!=="undefined"&&module.exports)module.exports=api;else root.GuidedEngine=api;
})(globalThis);
"use strict";
