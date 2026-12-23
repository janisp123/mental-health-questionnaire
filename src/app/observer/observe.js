(() => {
'use strict';
const root=document.getElementById('observe'), self=document.getElementById('guided-app');
if(!root || !self) return;
const {strings,bank}=JSON.parse(document.getElementById('questionnaire-data').textContent).observer;
const names={lv:'Latviešu',en:'English',ru:'Русский',uk:'Українська'};
const groups={
 relation:['child','partner','parent','sibling','relative','friend','student','another','refuse'],
 gender:['female','male','nonbinary','different','unknown','refuse'],
 contact:['daily','weekly','rare','none','unknown','refuse'],
 timing:['today','week','month','unknown','refuse'],
 frequency:['once','few','many','unknown','refuse'],
 duration:['recent','mid','long','always','unknown','refuse'],
 settings:['home','outside','online','multiple','unknown','refuse'],
 observe:['seen','absent','unsure','refuse']
};
const by=new Map(bank.map(row=>[row[0],row]));
const detail=new Set(['duration','frequency','settings','impact','example']);
const startKeys=['relation','age','gender','contact'];
const shortTimes=new Set(['danger','poison','imminent','babySafe','safeNow','orders','immediate','recentAttempt','ongoing']);
const optionalWhen=new Set(['energy','littleSleep','withdraw','down','postChange','freeze','loss','speech','social','focus','ritual','use','sleep','food','weight','voices','fear','med','disorg','memory','fall','babyconnect']);
let pending=null, picked, partialAt=null;
let lang='lv', screen='home', answers={}, current='', confirm=false, ageUnit='years', ageText='', textDraft='', editing=false;
const t=k=>strings[lang][k], put=(el,...children)=>{el.append(...children);return el};
function el(tag,cl,txt){
 const o=document.createElement(tag); if(cl)o.className=cl;
 if(txt!==undefined)o.textContent=txt;
 return o;
}
function button(key,cl,fn){
 const o=el('button',cl,t(key));o.type='button';o.dataset.act=key;o.onclick=fn;return o;
}
function select(items,value,cl,title,fn){
 const s=el('select',cl); s.setAttribute('aria-label',t(title));
 for(const [k,v] of Object.entries(items)) s.add(new Option(v,k));
 s.value=value;s.onchange=()=>fn(s.value);return s;
}
const focusPage=()=>{const h=root.querySelector('h1,h2');if(h){h.tabIndex=-1;h.focus({preventScroll:true})} scrollTo(0,0)};
function years(){
 const a=answers.age;
 return typeof a==='object'?a.value/(a.unit==='months'?12:1):null;
}
function ageOK(range){
 const n=years();if(range==='*')return true;
 if(n===null)return false;
 const [lo,hi]=range.split(':').map(parseFloat);
 return n>=lo&&(hi===undefined||n<hi+1);
}
function available([id,range,,level,gate]){
 const n=years();
 if(id==='words'||id==='unknownHurt')return n===null;
 if(id==='imminent'&&n!==null&&n<2)return false;
 if(id==='couple'&&answers.relation!=='partner')return false;
 if(n===null && ['withdraw','down','sleep','food','body','anger','relationship','worry','stress','voices','disorg','freeze','focus','sensory','ritual','use'].includes(id))return true;
 if(!ageOK(range))return false;
 return gate==='-'||gate.split(',').some(key=>answers[key]==='seen');
}
function timing(id){
 const level=by.get(id)?.[3];
 return !shortTimes.has(id)&&(optionalWhen.has(id)||['suicide','young','protect','urgent'].includes(level));
}
function path(){
 const route=[...startKeys];
 let relevant=false;
 for(const row of bank){
  if(!available(row))continue;
  const [id,,,level]=row;
  route.push(id);
  if(answers[id]!=='seen'||level==='context')continue;
  relevant=true;
  if(timing(id))route.push('@'+id);
 }
 for(const id of ['immediate','safeNow','ongoing']){
  const at=route.indexOf(id);
  if(at<0)continue;
  const trigger=route.find(k=>by.get(id)[4].split(',').includes(k)&&answers[k]==='seen');
  route.splice(at,1);
  route.splice(route.indexOf(trigger)+(route.includes('@'+trigger)?2:1),0,id);
 }
 if(relevant)route.push('duration','frequency','settings','impact','example');
 return route;
}
function prune(){
 let keep;
 do{
  keep=new Set(path());
  for(const key of Object.keys(answers))if(!keep.has(key))delete answers[key];
 }while(path().some(key=>!keep.has(key))||Object.keys(answers).some(key=>!path().includes(key)));
 if(!keep.has('example'))textDraft='';
}
function empty(){
 window.VisitSafety.reset();
 pending=null;partialAt=null;picked=undefined;
 answers={};current='';confirm=false;editing=false;screen='home';textDraft='';ageText='';ageUnit='years';render();
}
function go(key){
 if(!key){
  screen='report';current='';render();
  return;
 }
 screen='question';current=key;picked=answers[key];
 if(key==='age'){ageText=typeof answers.age==='object'?String(answers.age.value):'';ageUnit=answers.age?.unit||'years'}
 if(key==='example')textDraft=answers.example||'';
 render();
}
function record(value,finish=false){
 if(['relation','age'].includes(current)&&JSON.stringify(value)!==JSON.stringify(answers[current])&&path().slice(path().indexOf(current)+1).some(k=>k in answers)){
  pending={value,finish};render();return;
 }
 const before=path();
 if(value===undefined)delete answers[current];else answers[current]=value;
 prune();const route=path();
 if(finish){partialAt=current;editing=false;go(null);return}
 const pos=route.indexOf(current);
 const next=route[pos+1];
 if(!editing&&!next)partialAt=null;
 if(editing){
  const fresh=route.find((id,i)=>i>pos&&!before.includes(id)&&!(id in answers));
  if(fresh){editing=false;go(fresh)}else{editing=false;go(null)}
 }else go(next);
}
function back(){
 editing=false;
 const list=path(),i=list.indexOf(current);
 if(i>0)go(list[i-1]);else if(screen==='report')go(list.at(-1));else if(Object.keys(answers).length){confirm=true;render()}else empty();
}
function icon(kind){
 const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
 for(const [k,v] of Object.entries({width:26,height:26,viewBox:'0 0 24 24',fill:'none',stroke:'currentColor','stroke-width':1.7,'stroke-linecap':'round','stroke-linejoin':'round','aria-hidden':'true'}))svg.setAttribute(k,v);
 const line=document.createElementNS(svg.namespaceURI,'path');
 line.setAttribute('d',kind==='brand'?'M5 3h14v18H5z M9 8h6 M9 12h6 M9 16h3':kind==='me'?'M8 8a4 4 0 1 0 8 0a4 4 0 1 0-8 0 M4 21a8 7 0 0 1 16 0':'M5 8a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0-7 0 M2 20a6.5 6 0 0 1 13 0 M16 5a3 3 0 0 1 0 6 M17 14q5 1 5 6');
 svg.append(line);return svg;
}
// The theme belongs to the page, not either form's answer or recovery state.
const themeKey='visit-color-mode';
const hosted=location.origin==='https://questionnaire.paegle.dev';
let dark=false;
try { dark=hosted && localStorage.getItem(themeKey)==='dark'; } catch {}
function paintTheme(control,locale){
 const symbol=icon('brand');
 symbol.querySelector('path').setAttribute('d',dark
  ? 'M12 7a5 5 0 1 0 0 10 5 5 0 1 0 0-10 M12 2v2 M12 20v2 M2 12h2 M20 12h2 M5 5l1.5 1.5 M17.5 17.5L19 19 M5 19l1.5-1.5 M17.5 6.5L19 5'
  : 'M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10Z');
 control.replaceChildren(symbol,strings[locale][dark?'lightMode':'darkMode']);
}
// One shared timer. A change replaces the pending answer, never two steps.
const autoKey='visit-auto-continue';
let auto=false, timer, awaitingDismissal;
try { auto=hosted && localStorage.getItem(autoKey)==='on'; } catch {}
function cancelTimer(){
 awaitingDismissal?.abort();
 awaitingDismissal=undefined;
 clearTimeout(timer);
 timer=undefined;
}
function advanceAfterSelection(control,submit){
 cancelTimer();
 if(!auto||document.hidden)return;
 const popup=document.querySelector("#visit-safety[open]");
 if(popup){
  // Start the full one-second delay only when the person dismisses the notice.
  awaitingDismissal=new AbortController();
  popup.addEventListener("visit-dismiss",()=>advanceAfterSelection(control,submit),
   {once:true,signal:awaitingDismissal.signal});
  return;
 }
 timer=setTimeout(()=>{
  timer=undefined;
  if(auto&&control.isConnected&&!control.closest('[hidden]')&&!document.hidden)submit();
 },1000);
}
document.addEventListener('visibilitychange',()=>{if(document.hidden)cancelTimer()});
window.addEventListener('pagehide',cancelTimer);
self.addEventListener('change',event=>{
 const radio=event.target;
 if(!radio.matches('section input[type=radio]:checked'))return;
 const next=radio.closest('section').querySelector('button.primary');
 advanceAfterSelection(radio,()=>{if(radio.checked)next.click()});
});
function paintAuto(control,locale){
 control.textContent=strings[locale].autoContinue;
 control.title=strings[locale].autoHint;
 control.setAttribute('aria-checked',String(auto));
}
function headerControls(language){
 const control=el('button','theme');
 control.type='button';
 control.onclick=()=>{
  dark=!dark;
  document.documentElement.classList.toggle('visit-dark',dark);
  paintTheme(control,language.value);
  try { if(hosted)localStorage.setItem(themeKey,dark?'dark':'light'); } catch {}
 };
 paintTheme(control,language.value);
 const toggle=el('button','auto-continue');
 toggle.type='button';toggle.setAttribute('role','switch');
 toggle.onclick=()=>{
  cancelTimer();
  auto=!auto;
  paintAuto(toggle,language.value);
  try { if(hosted)localStorage.setItem(autoKey,auto?'on':'off'); } catch {}
 };
 paintAuto(toggle,language.value);
 return put(el('div','visit-controls'),control,toggle,language);
}
document.documentElement.classList.toggle('visit-dark',dark);
const selfLanguage=self.querySelector('[data-guided-language]');
const oldLabel=selfLanguage.closest('label');
oldLabel.replaceWith(headerControls(selfLanguage));

function openSelf(){
 self.hidden=false;root.hidden=true;
 const select=self.querySelector('[data-guided-language]');
 select.value=lang;select.dispatchEvent(new Event('change'));
 const h=self.querySelector('h1');if(h)h.focus();scrollTo(0,0);
}
function selfReturn(){
 paintAuto(self.querySelector('header .auto-continue'),selfLanguage.value);
 paintTheme(self.querySelector('header .theme'),selfLanguage.value);
 selfLanguage.setAttribute('aria-label',strings[selfLanguage.value].language);
 const section=self.querySelector('section');
 if(!section||section.hasAttribute('data-step')||section.querySelector('article,#finish-specialist-invitation'))return;
 const prev=section.querySelector('[data-act=return]');
 if(prev)return;
 const b=button('return','',()=>{lang=self.querySelector('[data-guided-language]').value;self.hidden=true;root.hidden=false;empty()});
 b.textContent=strings[self.querySelector('[data-guided-language]').value].return;
 section.append(b);
}
new MutationObserver(selfReturn).observe(self.querySelector('main'),{childList:true});
function welcome(main){
 const modes=el('div','modes');
 for(const key of ['me','other']){
  const b=button(key,'mode',()=>key==='me'?openSelf():go('relation'));
  b.replaceChildren(icon(key),put(el('span'),el('strong','',t(key)),el('small','',t(key+'Text'))),el('span','arrow','›'));
  modes.append(b);
 }
 main.append(el('h1','',t('welcome')),el('p','lead',t('intro')),modes,el('p','notice',t('now')),el('p','muted',t('limits')),put(el('details'),el('summary','',t('privacyTitle')),el('p','',t('private')),el('p','',t('instructions'))));
}
function answerButtons(options,save,onPick){
 const choices=el('div','choices');
 for(const value of options){
  const b=button(value,'choice',()=>{
   const changed=picked!==value;
   picked=value;
   for(const action of choices.children)action.setAttribute('aria-pressed',String(action===b));
   onPick();
   if(changed&&(window.VisitSafety.value(current,value)||
       (current==='@attempt'&&value==='today'&&answers.attempt==='seen'))){
    const age=years();
    window.VisitSafety.show(strings[lang],age!==null&&age<18?'warningChild':'warningObserver');
   }
   advanceAfterSelection(b,()=>save(false));
  });
  b.setAttribute('aria-pressed',String(value===picked));
  choices.append(b);
 }
 return choices;
}
function ageControl(card){
 const box=el('div','age'),i=el('input');i.type='number';i.inputMode='numeric';i.min=0;i.autocomplete='off';
 i.setAttribute('aria-label',t('age'));i.value=ageText;
 const units=select({years:t('years'),months:t('months')},ageUnit,'units','ageHint',v=>{cancelTimer();ageUnit=v;i.max=v==='years'?120:23});
 i.max=ageUnit==='years'?120:23;
 const error=el('p','alert',t('invalid'));error.hidden=true;error.setAttribute('role','alert');
 const save=finish=>{
  if(typeof picked==='string'){record(picked,finish);return}
  if(finish&&!i.value&&!i.validity.badInput){record(undefined,true);return}
  const v=i.valueAsNumber;
  if(!Number.isInteger(v)||v<0||v>Number(i.max)||!/^\d+$/.test(i.value)){error.hidden=false;i.focus();return}
  record({value:v,unit:ageUnit},finish);
 };
 const choices=answerButtons(['unknown','refuse'],save,()=>{i.value=ageText='';error.hidden=true});
 i.oninput=()=>{
  cancelTimer();ageText=i.value;picked=undefined;
  for(const action of choices.children)action.setAttribute('aria-pressed','false');
 };
 i.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();save(false)}};
 card.append(el('p','hint',t('ageHint')),put(box,i,units),choices,error,put(el('div','actions'),button('next','primary',()=>save(false))));
 return ()=>save(true);
}
function warningKeys(){
 const w=new Set();
 for(const [id,,,level] of bank){
  if(answers[id]!=='seen')continue;
  if(id==='postChange'){w.add('postHelp');continue}
  if(['medical','emergency','urgent','protect'].includes(level))w.add(level);
  if(id==='attempt'&&answers['@attempt']==='today')w.add('emergency');
  if(level==='suicide'||level==='young'){
   w.add(id==='attempt'&&answers['@attempt']==='older'?'pastHelp':'safetyHelp');
   if(years()!==null&&years()<8)w.add('youngHelp');
  }
  if(level==='child')w.add('childHelp');
 }
 if(w.has('emergency')||w.has('medical')){w.delete('urgent');w.delete('pastHelp')}
 if(w.has('safetyHelp'))w.delete('pastHelp');
 if(w.has('safetyHelp')&&years()>=8)w.add('check');
 return ['medical','emergency','safetyHelp','youngHelp','postHelp','protect','urgent','childHelp','pastHelp','check'].filter(k=>w.has(k));
}
function warnings(parent,which){
 if(!which.length)return;
 const alert=el('div','alert');alert.setAttribute('role','status');
 for(const w of which)alert.append(el('p','',t(w)));
 parent.append(alert);
}
function usesPeriod(key){
 return !shortTimes.has(key)&&!['attempt','post','postChange','past'].includes(key);
}
function question(main){
 const key=current,when=key.startsWith('@'),row=by.get(when?key.slice(1):key);
 const card=el('section','panel');card.dataset.question=key;
 const p=path(),i=p.indexOf(key),bar=el('progress');bar.value=i+1;bar.max=p.length;bar.setAttribute('aria-label',t('step'));
 const actions=el('div','actions'),h=el('h2','',t(key==='@attempt'?'attemptWhen':when?'timing':key));
 const first=key==='relation';
 const meta=put(el('div','meta'),el('span','',t('step')+' '+(i+1)+' / '+p.length),button('reset','link',()=>{confirm=true;render()}));
 card.append(meta,bar);
 const group=when?'follow':row?row[2]:detail.has(key)?'context':'about';
 card.append(el('p','eyebrow',t(group)));
 const active=warningKeys(),prev=p[i-1]?.replace(/^@/,'');
 if(when)card.append(el('p','hint',t(key.slice(1))));
 card.append(h);
 if(key==='@attempt')card.append(el('p','hint',t('attemptTimeHint')));
 if(first)card.append(el('p','hint',t('instructions')),el('p','muted',t('private')));
 if(key==='gender')card.append(el('p','hint',t('genderHint')));
 if(key==='contact'&&years()===null)card.append(el('p','hint',t('ageMissing')));
 if(key==='danger'&&years()!==null&&years()<8)card.append(el('p','hint',t('worryChild')));
 if(row&&!when&&usesPeriod(key))card.append(el('p','hint',t('period')));
 if(active.length&&answers[prev]==='seen'&&(!p[i-1]?.startsWith('@')||prev==='attempt'&&answers['@attempt']==='today')&&['medical','emergency','suicide','young','urgent','protect','child'].includes(by.get(prev)?.[3]))warnings(card,active.filter(k=>k!=='check'));
 let finish=()=>record(picked,true);
 if(key==='age')finish=ageControl(card);
 else if(key==='example'){
  finish=()=>record(textDraft.trim()||undefined,true);
  const input=el('textarea');input.autocomplete='off';input.spellcheck=false;input.maxLength=500;input.value=textDraft;
  input.setAttribute('aria-label',t(key));input.oninput=()=>{textDraft=input.value};
  card.append(el('p','hint',t('exampleHint')),input,put(el('div','actions'),button('report','primary',()=>record(input.value.trim()||undefined))));
 }else{
  let opts=when?groups.timing:(groups[key]||groups.observe);
  if(key==='@attempt'||key==='@postChange')opts=[...opts.slice(0,3),'older',...opts.slice(3)];
  const next=button('next','primary',()=>record(picked));
  next.disabled=picked===undefined;
  card.append(answerButtons(opts,()=>record(picked),()=>{next.disabled=false}));
  actions.append(next);
 }
 actions.append(button('back','secondary',back),button('skip','link',()=>record(undefined)));
 const early=button('finishEarly','finish-early',finish);
 card.append(actions,early);main.append(card);
 if(active.length)main.append(put(el('details','noprint'),el('summary','',t('safetyTitle'))));
 if(active.length)warnings(main.lastChild,active);
 if(first||key==='danger'||shortTimes.has(key))main.append(el('p','notice',t('now')));
}
function value(id){
 const a=answers[id];
 if(id==='example')return a;
 if(id==='age'&&typeof a==='object'){
  const loc={lv:'lv-LV',uk:'uk-UA',ru:'ru-RU',en:'en-GB'}[lang];
  try{return new Intl.NumberFormat(loc,{style:'unit',unit:a.unit==='months'?'month':'year',unitDisplay:'long'}).format(a.value)}
  catch{return a.value+' '+t(a.unit)}
 }
 return t(a);
}
// Reports on screen include private guidance. Only the named answer rows and
// their context belong in the mail draft, copy fallback and printed report.
window.VisitReportActions=function(article,copy,rows,{partial,observer,period}){
 const header=[observer?copy.observerHeader:copy.selfHeader];
 if(partial)header.push(copy.partialHeader);
 if(period)header.push(copy.periodHeader);
 const title=header.join(' · ');
 const printout=el('div','visit-print');
 article.classList.add('visit-report');
 article.append(printout);
 if(rows.length){
  printout.append(el('h2','',title));
  for(const row of rows){
   if(observer)printout.append(el('p','',row.plain));
   else {
    // Reuse the escaped report entry so reviewed answer emphasis survives printing.
    const entry=el('div');entry.innerHTML=row.html;
    printout.append(entry.firstChild);
   }
  }
 }
 const panel=el('div','report-actions noprint');
 const controls=el('div','report-buttons');
 const send=el('button','primary',copy.send), print=el('button','secondary',copy.print);
 send.type=print.type='button';
 send.dataset.act='send';print.dataset.act='print';
 send.disabled=print.disabled=!rows.length;
 print.onclick=()=>window.print();
 send.onclick=()=>{
  const text=[title,...rows.map(row=>row.plain)].join('\n');
  // Mail handlers may be missing or shorten long drafts. Keep the entire text available.
  const fallback=el('details','report-copy'), field=el('textarea');
  field.readOnly=true;field.autocomplete='off';field.spellcheck=false;
  field.setAttribute('aria-label',copy.copyText);
  field.value=text;
  field.onclick=()=>field.select();
  const copyButton=el('button','secondary',copy.copyText);
  const status=el('span');status.setAttribute('role','status');
  copyButton.type='button';
  copyButton.onclick=async()=>{
   try{
    await navigator.clipboard.writeText(text);
    status.textContent=copy.copied;
   }catch{
    field.focus();field.select();
    status.textContent=copy.manualCopy;
   }
  };
  fallback.append(el('summary','',copy.copyHint),field,copyButton,status);
  panel.replaceChildren(controls,note,fallback);
  const link=el('a');
  const body=text.replace(/\r\n?|\n/g,'\r\n').replace(/[\uD800-\uDFFF]/gu,'\uFFFD');
  link.href='mailto:?subject='+encodeURIComponent(copy.mailSubject)+'&body='+encodeURIComponent(body);
  link.click();
 };
 const note=el('p','muted',rows.length?copy.sendHint:copy.noEntries);
 controls.append(send,print);
 panel.append(controls,note);
 return panel;
};
function report(main){
 const data=path().filter(k=>answers[k]!==undefined&&!k.startsWith('@'));
 const article=el('article','summary');
 article.append(el('p','eyebrow',t('brand')),el('h1','',t('heading')),el('p','',t('source')));
 if(partialAt)article.append(el('p','partial-note',t('partialNote')));
 const rows=[];
 const show=(label,items)=>{
  if(!items.length)return;
  const dl=el('dl');
  for(const id of items){
   const row=el('div');row.dataset.entry=id;
   const parts=[];
   const add=(label,answer)=>{
    row.append(el('dt','',label),el('dd','',answer));
    parts.push(label+' '+answer);
   };
   add(t(id),value(id));
   if(answers['@'+id])add(t(id==='attempt'?'attemptLabel':'when'),value('@'+id));
   rows.push({plain:parts.join(' · ')});
   dl.append(row);
  }
  article.append(el('h2','',t(label)),dl);
 };
 warnings(article,warningKeys());
 show('about',data.filter(id=>startKeys.includes(id)));
 const observations=data.filter(k=>!startKeys.includes(k)&&!detail.has(k));
 const serious=k=>!['normal','context'].includes(by.get(k)?.[3]);
 const seen=observations.filter(k=>answers[k]==='seen');
 show('first',seen.filter(serious));
 show('positive',seen.filter(k=>!serious(k)));
 show('context',data.filter(k=>detail.has(k)));
 if(!seen.some(k=>by.get(k)?.[3]!=='context')&&!answers.example)article.append(el('p','notice',t('empty')));
 article.append(el('p','notice',t('guide')),el('p','muted',t('period')));
 show('declined',observations.filter(k=>answers[k]==='refuse'));
 show('uncertain',observations.filter(k=>answers[k]==='unsure'));
 show('negative',observations.filter(k=>answers[k]==='absent'));
 article.append(el('p','muted',t('screenOnly')),el('p','muted',t('limits')),el('p','notice',t('now')));
 const actions=put(el('div','actions noprint'),button('edit','secondary',()=>{screen='edit';render()}),button('reset','link',()=>{confirm=true;render()}));
 if(partialAt&&path().includes(partialAt))actions.prepend(button('resumeEarly','secondary',()=>go(partialAt)));
 const period=observations.some(usesPeriod);
 main.append(window.VisitReportActions(article,strings[lang],rows,{partial:partialAt,observer:true,period}),article,actions);
}
function edit(main){
 main.append(el('h1','',t('edit')),put(el('div','actions'),button('report','primary',()=>go(null))));
 const list=el('div','choices');
 for(const k of path()){
  const b=button('edit','choice',()=>{editing=true;go(k)});
  b.dataset.edit=k;
  b.textContent=(k.startsWith('@')?t(k.slice(1))+' · '+t(k==='@attempt'?'attemptLabel':'when'):t(k))+' — '+(k in answers?value(k):'…');
  list.append(b);
 }
 main.append(list,put(el('div','actions'),button('report','primary',()=>go(null))));
}
function render(){
 cancelTimer();
 document.documentElement.lang=lang;
 document.title=t('brand');
 const header=put(el('header','noprint'),put(el('div','brand'),icon('brand'),t('brand')),headerControls(select(names,lang,'lang','language',v=>{lang=v;render()})));
 const main=el('main');root.replaceChildren(header,main);
 if(pending){
  main.append(el('h1','',t('restartPrompt')),put(el('div','actions'),
   button('keep','secondary',()=>{pending=null;if(editing){editing=false;go(null)}else go(current)}),
   button('change','primary',()=>{
    const {value,finish}=pending;pending=null;partialAt=null;editing=false;textDraft='';ageText='';ageUnit='years';
    window.VisitSafety.reset();
    answers=current==='age'&&'relation' in answers?{relation:answers.relation}:{};
    record(value,finish);
   })));
 }else if(confirm){
  main.append(el('h1','',t('confirm')),put(el('div','actions'),button('cancel','primary',()=>{confirm=false;render()}),button('yesClear','secondary',empty)));
 }else if(screen==='home')welcome(main);
 else if(screen==='report')report(main);
 else if(screen==='edit')edit(main);
 else question(main);
 focusPage();
}
selfReturn();render();
})();
