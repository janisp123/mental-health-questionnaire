/* Short self-report for adults. No access to Full storage or navigation. */
(function(root){
"use strict";
const homeLabels={
 en:["Turn off saving and delete Guided progress","Turn on Guided saving"],
 lv:["Izslēgt saglabāšanu un dzēst vadītās anketas progresu","Ieslēgt vadītās anketas saglabāšanu"],
 ru:["Отключить сохранение и удалить прогресс короткой анкеты","Включить сохранение короткой анкеты"],
 uk:["Вимкнути збереження й видалити збережені дані короткої анкети","Увімкнути збереження короткої анкети"],
};
function guidedBank(data){
 const apply=q=>{
  const over=data.guided.overrides[q.id];
  if(!over)return q;
  const {translations,...props}=over;
  const tr=Object.fromEntries(Object.entries(q.translations).map(([l,x])=>{
   const patch=translations?.[l];
   return [l,patch?{...x,...patch}:x];
  }));
  return {...q,...props,translations:tr};
 };
 return {...data.guided.policy,ui:data.ui,groups:data.groups.map(g=>({...g,questions:g.questions.map(apply)}))};
}
// A few source labels also contain instructions. Condense those labels
// only for delivery. Never search or rewrite a respondent's text or choices.
const timeOnly=new Set([
 "M01_17","M10_13","M14_02","M14_03","M14_04","M15_15","M15_16","M15_17","M15_19","M15_20",
 "M18_13","M18_16","M18_18","M19_08","M19_13","M19_14","M19_15","M19_16","M19_19",
 "M21_14","M30_17","M32_31","M32_32","M32_33","M32_34"
]);
function deliveryQuestion(q,lang,copy){
 const source=q.translations[lang];
 let {title,time}=source;
 if(timeOnly.has(q.id))time=time.split(". ")[0]+".";
 if(/^M05_(0[2-9]|11)$/.test(q.id))time=copy.episodeTime;
 if(q.id==="M06_26")time=copy.occasionTime;
 if(q.id==="M04_01")time=copy.lifetimeTime;
 if(q.id==="M32_33")title=title.split("? ")[0]+"? "+copy.singleEvent;
 if(q.id==="M10_01"||q.translations.en.title.endsWith(" Select all that apply.")){
  title=title.replace(/\? .+$/,"?");
 }
 return {...q,translations:{...q.translations,[lang]:{...source,title,time}}};
}
function mount(host,bank,reportAssets,guided,initialLanguage){
const E=GuidedEngine;
const finishInvitation={
 en:"Whatever your answers, consider bringing your report to a mental health professional. It can help you start the conversation.",
 lv:"Neatkarīgi no atbildēm apsveriet iespēju parādīt pārskatu psihiskās veselības speciālistam. Tas var palīdzēt sākt sarunu.",
 ru:"Какими бы ни были Ваши ответы, Вы можете показать отчёт специалисту по психическому здоровью. Это может помочь начать разговор.",
 uk:"Незалежно від Ваших відповідей Ви можете показати звіт фахівцеві з психічного здоров’я. Це може допомогти розпочати розмову.",
};
const previewReportLabels={en:"Preview the report for your doctor",lv:"Ārstam paredzētā pārskata priekšskatījums",ru:"Предпросмотр отчёта для врача",uk:"Перегляд звіту для лікаря"};
const qaMeanings=guided.answerMeanings;
const qaAnswerOrder=["NEVER","NO","PAST_ONLY","YES","RECENT","NO_RECALL","UNSURE","NOT_APPLICABLE","REFUSED"];
function orderedChoices(q){
 const items=q.choiceCodes.map((code,i)=>({code,i,meaning:qaMeanings[q.id]?.[code]?.split(":")[0]}));
 const yesNo=items.every(item=>qaAnswerOrder.includes(item.meaning))&&
  items.some(item=>qaAnswerOrder.indexOf(item.meaning)<5);
 if(yesNo)items.sort((a,b)=>qaAnswerOrder.indexOf(a.meaning)-qaAnswerOrder.indexOf(b.meaning));
 return items;
}
const L={
en:{
  "title": "About myself",
  "banner": "Visit Preparation Tool",
  "start": "Start the questionnaire",
  "back": "Back",
  "next": "Continue",
  "decline": "Prefer not to answer",
  "offer": "Would you like more questions about this topic?",
  "more": "Show follow-up questions",
  "moveOn": "Move to the next topic",
  "done": "Your answers are ready",
  "invalid": "Please select a valid answer combination, or decline.",
  "help": "Support",
  "edit": "Edit topic choices",
  "addMedicine": "Add another medication",
  "identity": "No name or identifying details are needed."
},
lv:{
  "title": "Par sevi",
  "banner": "Rīks vizītes sagatavošanai",
  "start": "Sākt vadīto anketu",
  "back": "Atpakaļ",
  "next": "Turpināt",
  "decline": "Nevēlos atbildēt",
  "offer": "Vai vēlaties atbildēt uz papildu jautājumiem par šo tēmu?",
  "more": "Rādīt papildjautājumus",
  "moveOn": "Pāriet pie nākamās tēmas",
  "done": "Jūsu atbildes ir apkopotas",
  "invalid": "Izvēlieties derīgu atbilžu kombināciju vai atsakieties atbildēt.",
  "help": "Atbalsts",
  "edit": "Mainīt tēmu izvēli",
  "addMedicine": "Pievienot vēl vienu medikamentu",
  "identity": "Vārds un citi personas dati nav vajadzīgi."
},
ru:{
  "title": "О себе",
  "banner": "Подготовка к приёму",
  "start": "Начать анкету",
  "back": "Назад",
  "next": "Продолжить",
  "decline": "Предпочитаю не отвечать",
  "offer": "Хотите ответить на дополнительные вопросы по этой теме?",
  "more": "Показать дополнительные вопросы",
  "moveOn": "Перейти к следующей теме",
  "done": "Ваши ответы собраны",
  "invalid": "Выберите допустимое сочетание ответов или откажитесь отвечать.",
  "help": "Поддержка",
  "edit": "Изменить выбор темы",
  "addMedicine": "Добавить ещё один препарат",
  "identity": "Имя и другие личные данные не нужны."
},
uk:{
  "title": "Про себе",
  "banner": "Підготовка до візиту",
  "start": "Почати анкету",
  "back": "Назад",
  "next": "Продовжити",
  "decline": "Не хочу відповідати",
  "offer": "Хочете відповісти на додаткові запитання з цієї теми?",
  "more": "Показати додаткові запитання",
  "moveOn": "Перейти до наступної теми",
  "done": "Ваші відповіді зібрано",
  "invalid": "Оберіть допустиме поєднання відповідей або відмовтеся відповідати.",
  "help": "Підтримка",
  "edit": "Змінити вибір тем",
  "addMedicine": "Додати ще один препарат",
  "identity": "Ім’я та інші особисті дані не потрібні."
},};
let earlyReport=false,edited=false;
const notified=new Set();
let lang=initialLanguage,state={answers:{},depth:{},mode:"guided"},current=null,screen="home",draft=[],textDraft="",meds=[];
const main=host.querySelector("[data-guided-main]"),locale=host.querySelector("[data-guided-language]");
locale.value=lang;
const device=GuidedDevice(bank,E,Object.keys(L));
const privacy={
 en:["This tool gives no diagnosis. It cannot predict suicide or rule out danger.","Your progress is saved only in this browser. Anyone using this browser may see it.","This version does not save your progress. You can still complete the questionnaire in this session.","Resume the guided questionnaire","Delete saved progress","Delete your saved progress on the guided questionnaire from this browser?","Your saved progress is unavailable or has changed in another tab. Reload the page before continuing."],
 lv:["Šis rīks nenosaka diagnozi. Tas nevar paredzēt pašnāvību vai izslēgt apdraudējumu.","Atbildes saglabājas tikai šajā pārlūkā. Tās var redzēt ikviens, kurš lieto šo pārlūku.","Šajā versijā progress netiek saglabāts. Anketu varat pabeigt šajā sesijā.","Turpināt anketu","Dzēst saglabāto progresu","Vai dzēst saglabāto izmēģinājumu no šī pārlūka?","Saglabātie dati nav pieejami vai ir mainīti citā cilnē. Pārlādējiet lapu."],
 ru:["Этот инструмент не ставит диагноз. По ответам нельзя предсказать самоубийство или исключить опасность.","Ответы сохраняются только в этом браузере. Их может увидеть любой, кто им пользуется.","В этой версии прогресс не сохраняется. Вы можете закончить заполнение анкеты в этом сеансе.","Продолжить тест","Удалить сохранённый прогресс","Удалить сохранённый тест из этого браузера?","Сохранённые данные недоступны или изменились в другой вкладке. Перезагрузите страницу."],
 uk:["Цей інструмент не встановлює діагнозу. За відповідями неможливо передбачити самогубство чи виключити небезпеку.","Відповіді зберігаються лише в цьому браузері. Їх може побачити кожен, хто ним користується.","У цій версії Ваш прогрес не зберігається. Ви можете завершити анкету під час цього сеансу.","Продовжити тест","Видалити збережені відповіді","Видалити збережені дані короткої анкети з цього браузера?","Збережені дані недоступні або змінилися в іншій вкладці. Перезавантажте сторінку."]
};
const outcomeLabels={
 en:["Answered","Questions declined","Follow-up questions declined","Not asked","Asked but unanswered"],
 lv:["Atbildēts","Izlaistie jautājumi","Izlaistie papildjautājumi","Neuzdotie jautājumi","Uzdotie jautājumi bez atbildes"],
 ru:["Отвечено","Пропущенные вопросы","Пропущенные уточняющие вопросы","Незаданные вопросы","Заданные вопросы без ответа"],
 uk:["З відповіддю","Відмова від відповіді","Відмова від додаткових запитань","Запитання не ставили","Поставлені запитання без відповіді"],
};
function n(tag,str,attrs={}){const x=document.createElement(tag);if(str!=null)x.textContent=str;for(const [k,v] of Object.entries(attrs))x.setAttribute(k,v);return x;}
function button(label,fn,primary=false){const x=n("button",label,{type:"button",class:primary?"primary":""});x.onclick=fn;return x;}
function path(){return E.steps(bank,state);}
function retainHiddenAsDrafts(){
 const retained=state.draftAnswers??={};
 // Remove newly ineligible answers before computing the next route or report.
 // Repeat because a hidden answer may itself have controlled another condition.
 for(;;){
  const active=new Set(path().filter(step=>step.kind==="question").map(step=>step.id));
  const hidden=Object.keys(state.answers).filter(id=>!active.has(id));
  if(!hidden.length)return;
  for(const id of hidden){
   if(state.answers[id].kind!=="skip")retained[id]=state.answers[id];
   delete state.answers[id];
  }
 }
}
const reconfirmNote={
 en:"Your previous answer is shown. Confirm it or choose a different answer.",
 lv:"Redzama Jūsu iepriekšējā atbilde. Apstipriniet to vai izvēlieties citu.",
 ru:"Показан Ваш предыдущий ответ. Подтвердите его или выберите другой.",
 uk:"Показано Вашу попередню відповідь. Підтвердьте її або виберіть іншу."
};
function select(id,remember=false){edited=false;current=id;if(id&&!id.startsWith("depth-"))(state.seen??={})[id]=true;screen=id?"flow":"done";const a=state.answers[id]??state.draftAnswers?.[id];draft=a?.thoughtHistory==="past-only"?["E"]:[...(a?.codes??[])];textDraft=a?.value??"";meds=(a?.entries??[]).map(x=>({...x}));if(remember)device.save(state,lang,current);render();}
function move(dir,remember=false){const p=path(),i=p.findIndex(x=>x.id===current);if(dir<0&&i===0){screen="home";render();return;}select(p[i+dir]?.id??null,remember);}
function storeAnswer(answer){
 state.answers[current]=answer;
 if(state.draftAnswers)delete state.draftAnswers[current];
 retainHiddenAsDrafts();
}
function proceed(answer){
 const old=path();
 const resolved=old.findIndex(x=>x.id===current);
 storeAnswer(answer);
 const p=path(),now=p.findIndex(x=>x.id===current),next=now>=0?p[now+1]:old.slice(resolved+1).find(x=>p.some(y=>y.id===x.id));
 select(next?.id??null,true);
}
function pickDepth(value){const x=path().find(k=>k.id===current);state.depth[x.module]=value;retainHiddenAsDrafts();move(1,true);}
const introduction={
 en:"This questionnaire helps you prepare for a conversation with a mental health professional. We begin with questions about suicide and self-harm. Each safety question matters on its own. Your answers help us skip unrelated follow-ups. You can skip any question.",
 lv:"Šī anketa palīdz sagatavoties sarunai ar psihiskās veselības speciālistu. Sākumā uzdosim jautājumus par pašnāvību un kaitējuma nodarīšanu sev. Katrs drošības jautājums ir svarīgs pats par sevi. Jūsu atbildes palīdz izlaist papildjautājumus, kas uz Jums neattiecas. Varat izlaist jebkuru jautājumu.",
 ru:"Эта анкета поможет Вам подготовиться к разговору со специалистом по психическому здоровью. Вначале мы зададим вопросы о самоубийстве и причинении вреда себе. Каждый вопрос о безопасности важен сам по себе. Ваши ответы помогут пропустить уточняющие вопросы, которые к Вам не относятся. Вы можете пропустить любой вопрос.",
 uk:"Ця анкета допоможе Вам підготуватися до розмови з фахівцем із психічного здоров’я. Спочатку ми запитаємо про самогубство та завдання собі шкоди. Кожне запитання про безпеку важливе саме по собі. Ваші відповіді допоможуть пропустити уточнювальні запитання, які Вас не стосуються. Ви можете пропустити будь-яке запитання.",
};
function start(){
 notified.clear();
 if(reportAssets.observer)root.VisitSafety.reset();
 state={answers:{},depth:{},mode:"guided"};
 select(path()[0]?.id);
}
function medicineControl(parent){
 const labels=bank.ui[lang].medicine;
 if(!meds.length)meds.push({});
 const rows=n("div");parent.append(rows);
 function fill(){
  rows.replaceChildren();
  meds.forEach((value,i)=>{
   const fields=n("fieldset");fields.append(n("legend",labels.entry+" "+(i+1)));
   for(const [key,name] of Object.entries(labels.fields)){
    const label=n("label",name,{class:"write"}),input=n("input",null,{type:"text",maxlength:"200",autocomplete:"off"});
    input.value=value[key]??"";input.oninput=()=>value[key]=input.value;label.append(input);fields.append(label);
   }
   fields.append(button(labels.remove,()=>{meds.splice(i,1);fill();}));rows.append(fields);
  });
 }
 fill();
 parent.append(button(L[lang].addMedicine,()=>{if(meds.length<12){meds.push({});fill();}}));
}
function render(){
 document.documentElement.lang=lang;
 document.title=L[lang].banner;
 host.querySelector("[data-guided-brand]").textContent=L[lang].banner;

 const visit=reportAssets.observer?.strings[lang];
 const ui=bank.ui[lang],pvt=privacy[lang];main.replaceChildren();
 const section=n("section"),label=(str,cls)=>n("p",str,{class:cls??"sub"});
 const end=n("details");end.append(n("summary",L[lang].help),label(ui.emergencyBody),label(ui.supportBody));main.append(section,end);
 const head=(text)=>{const h=n("h1",text,{tabindex:"-1"});section.append(h);return h;};
 let reminder=false,rows=[];
 function makeReport(){
  const {questions,answers,presentation}=GuidedReleaseReport.make(E,bank,reportAssets,state,lang);
  // A resumed file can contain answers never shown in this session.
  // Keep the original past-only marker and avoid repeating a dismissed notice.
  if(visit)for(const id of Object.keys(answers)){
   if(!notified.has(id)&&root.VisitSafety.value(id,state.answers[id])){
    reminder=true;notified.add(id);
   }
  }
  if(visit)rows=QuestionnaireReports.entries(
   questions.map(q=>deliveryQuestion(q,lang,visit)),answers,lang,presentation,reportAssets.ui[lang].medicine);
  const output=n("article");output.innerHTML=QuestionnaireReports.doctorMarkup(questions,answers,lang,reportAssets.ui[lang],presentation);
  return output;
 }
 if(screen==="home"){
  head(L[lang].title);section.append(label(introduction[lang]),label(pvt[0]),label(pvt[device.enabled()?1:2]));
  const notes=n("details"),list=n("ul");
  for(const entry of ui.notesHistory)list.append(n("li",entry));
  notes.append(n("summary",ui.notesTitle),list);main.append(notes);
  const saved=device.resume();
  if(saved){
   const resume=button(pvt[3],()=>{
    const s=device.resume();if(!s){render();return;}
    ({state,lang}=s);locale.value=lang;select(s.current);
   },true);
   resume.id="guided-resume";section.append(resume);
  }else if(!device.hasRaw())section.append(button(L[lang].start,start,true));

 }else if(screen==="done"){
  head(L[lang].done);
  const states=Object.values(E.outcome(bank,state)), summary=n("ul",null,{class:"sub"});
  ["answered","declined","follow-up-declined","not-asked","unanswered"].forEach((key,i)=>{
   summary.append(n("li",outcomeLabels[lang][i]+": "+states.filter(s=>s===key).length));
  });
  const invitation=n("p",finishInvitation[lang],{id:"finish-specialist-invitation"});
  if(visit){
   const output=makeReport();
   section.classList.add("visit-finished");
   section.append(root.VisitReportActions(output,visit,rows,{partial:false}),invitation,output,summary);
  }else section.append(summary,invitation,button(previewReportLabels[lang],()=>{screen="report";render();},true));
  section.append(button(L[lang].edit,()=>select(path().find(x=>x.kind==="depth")?.id??path().at(-1)?.id)),button(L[lang].back,()=>{screen="home";render();}));
 }else if(screen==="report"){
  const output=makeReport();
  if(visit)section.append(root.VisitReportActions(output,visit,rows,{partial:earlyReport}));
  if(earlyReport){
   output.prepend(n("p",visit.partialNote,{class:"partial-note",tabindex:"-1"}));
   const resume=button(visit.resumeEarly,()=>{earlyReport=false;screen="flow";render();},true);
   resume.dataset.resumeEarly="";
   section.append(output,resume);
   output.firstChild.focus({preventScroll:true});
  }else section.append(output,button(L[lang].back,()=>{screen="done";render();}));
 }else{
  const p=path(),x=p.find(a=>a.id===current);if(!x){select(p.find(s=>!state.answers[s.id])?.id);return;}
  const title=bank.titles[lang][x.module];
  let readAnswer=()=>null;
  section.addEventListener("input",()=>{edited=true;});
  section.dataset.step=x.id;section.append(label(title+" · "+(p.indexOf(x)+1)+" / "+p.length,"eyebrow"));
  if(x.kind==="depth"){
   head(L[lang].offer);section.append(button(L[lang].more,()=>pickDepth(true),true),button(L[lang].moveOn,()=>pickDepth(false)));
  }else{
   const q=x.q,local=q.translations[lang],aid=QuestionnaireScreens.guidance(q,local,ui);
   const thought=x.id==="M06_01"?GuidedReleaseReport.thoughtPrompt(lang):null;
   const questionTitle=thought?.[0]??local.title;
   head(questionTitle);if(state.draftAnswers?.[q.id])section.append(label(reconfirmNote[lang]));
   if(local.time&&!thought)section.append(label(aid.month?ui.recallMonth28:local.time));
   if(local.help)section.append(label(local.help));
   if(q.multi)section.append(label(q.maxChoices?ui.multiMaxHint.replace("{count}",String(q.maxChoices)):ui.multiHint));
   if(aid.exact)section.append(label(ui.frequencyEstimate));
   let warning=n("p","",{role:"alert",class:"error"});
   if(q.type==="choice"){
    const opts=n("fieldset"),legend=n("legend",questionTitle,{class:"sr"}),controls=[];
    opts.append(legend);
    const options=thought?["A","E","B","C","D"].map(code=>({code,i:q.choiceCodes.indexOf(code)})):orderedChoices(q);
    const thoughtLabels=thought?{A:thought[1],E:thought[2],B:thought[3]}:{};
    options.forEach(({code:c,i})=>{
     const row=n("label",null,{class:"choice"}),input=n("input",null,{type:q.multi?"checkbox":"radio",name:"choice",value:c});
     input.checked=draft.includes(c);controls.push(input);
     input.onchange=()=>{
      if(!q.multi)draft=[c];
      else if(!input.checked)draft=draft.filter(k=>k!==c);
      else if((q.exclusive||"").includes(c))draft=[c];
      else draft=[...draft.filter(k=>!(q.exclusive||"").includes(k)),c];
      for(const ctrl of controls)ctrl.checked=draft.includes(ctrl.value);
      warning.textContent="";
      // Check only the newly selected option. Unticking a box or adding a
      // neutral choice must not repeat a warning for a different box.
      if(visit&&input.checked){
       const choice=thought&&c==="E"?{kind:"choice",codes:["A"],thoughtHistory:"past-only"}:{kind:"choice",codes:[c]};
       if(root.VisitSafety.value(x.id,choice)){
        notified.add(x.id);
        root.VisitSafety.show(visit,"warningSelf");
       }
      }
     };
     row.append(input,n("span",thoughtLabels[c]??aid.labels?.[i]??local.choices[c]??c));opts.append(row);
    });
    if(aid.exact){
     const ranges=n("details"),list=n("ul");q.choiceCodes.forEach(c=>list.append(n("li",local.choices[c])));
     ranges.append(n("summary",ui.frequencyOriginalRanges),list);section.append(ranges);
    }
    readAnswer=()=>{
     if(!draft.length)return null;
     const pastOnly=thought&&draft.length===1&&draft[0]==="E";
     const codes=pastOnly?["A"]:[...draft];
     if(!E.codesValid(q,codes))return null;
     const answer={kind:"choice",codes};
     if(thought&&codes[0]==="A")answer.thoughtHistory=pastOnly?"past-only":"never";
     return answer;
    };
    section.append(opts,warning,button(L[lang].next,()=>{
     const answer=readAnswer();
     if(!answer){warning.textContent=L[lang].invalid;return;}
     proceed(answer);
    },true));
   }else if(q.type==="medicineList"){
    section.append(label(L[lang].identity));medicineControl(section);
    readAnswer=()=>{
     const entries=meds.filter(x=>Object.values(x).some(v=>v.trim()));
     return entries.length?{kind:"medicineList",entries:entries.map(x=>({...x}))}:null;
    };
    section.append(button(L[lang].next,()=>proceed(readAnswer()??{kind:"skip"}),true));
   }else{
    section.append(label(L[lang].identity));const input=n("input",null,{type:"text",maxlength:"200",autocomplete:"off",placeholder:local.title,"aria-label":local.title});
    input.value=textDraft;input.oninput=()=>textDraft=input.value;
    readAnswer=()=>textDraft.trim()?{kind:"shortText",value:textDraft}:null;
    section.append(input,button(L[lang].next,()=>proceed(readAnswer()??{kind:"skip"}),true));
   }
   if(q.type!=="choice"||!q.choiceCodes.some(c=>q.answerStatus?.[c]==="refused")){
    const decline=button(L[lang].decline,()=>proceed({kind:"decline"}));
    decline.dataset.decline="";section.append(decline);
   }
  }
  if(x.kind==="question"){
   const skip=button(ui.skipQuestion,()=>proceed({kind:"skip"}));skip.dataset.skip="";section.append(skip);
  }
  if(visit){
   const finish=button(visit.finishEarly,()=>{
    if(x.kind==="question"){
     const answer=readAnswer();
     if(x.q.type==="choice"&&draft.length&&!answer){
      section.querySelector(".error").textContent=L[lang].invalid;return;
     }
     // A hidden draft must be explicitly confirmed before it can enter a report.
     if(!state.draftAnswers?.[current] || edited){
      if(answer)storeAnswer(answer);
      else if(edited)storeAnswer({kind:"skip"});
     }
    }
    device.save(state,lang,current);
    earlyReport=true;screen="report";render();
   });
   finish.dataset.finishEarly="";
   section.append(finish);
  }
  section.append(button(L[lang].back,()=>move(-1)));
 }
 const tail=n("div",null,{class:"guided-save-controls"});
  if(device.available()){
   const toggle=button(homeLabels[lang][device.enabled()?0:1],()=>{
    const next=!device.enabled();
    if(!next&&!window.confirm(pvt[5]))return;
    if(device.setEnabled(next)&&next&&(screen==="flow"||screen==="done"))device.save(state,lang,current);
    render();
   });
   toggle.id="guided-toggle-save";tail.append(toggle);
  }
 if(device.hasRaw()&&screen!=="report"){
  const remove=button(pvt[4],()=>{
   if(!window.confirm(pvt[5]))return;
   if(device.remove()){state={answers:{},depth:{},mode:"guided"};current=null;screen="home";}
   render();
  });
  remove.id="guided-delete";tail.append(remove);
 }
 if(tail.childElementCount)main.append(tail);
 if(device.failed())section.append(n("p",pvt[6],{class:"private-storage-warning",role:"status"}));
 main.querySelector("h1")?.focus({preventScroll:true});
 window.scrollTo(0,0);
 if(reminder)root.VisitSafety.show(visit,"warningSelf");
}
locale.onchange=()=>{lang=locale.value;if(screen==="flow"||screen==="done")device.save(state,lang,current);render();};
render();


}
function boot(){
 const host=document.getElementById("app"),data=JSON.parse(document.getElementById("questionnaire-data").textContent);
 if(!host||!data.guided)return;
 host.id="guided-app";
 host.innerHTML='<header><span data-guided-brand></span><label><select data-guided-language aria-label="Language"><option value="lv">Latviešu</option><option value="en">English</option><option value="ru">Русский</option><option value="uk">Українська</option></select></label></header><main data-guided-main></main><footer><span class="creator-credit"><a href="https://paegle.dev/" target="_blank" rel="noopener noreferrer" referrerpolicy="no-referrer">paegle.dev</a> · 2026</span></footer>';
 mount(host,guidedBank(data),data,data.guided,"lv");
}
boot();
})(globalThis);
