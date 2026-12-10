/* Optional, unpublished Guided mode. Full keeps its own DOM and recovery. */
(function(root){
"use strict";
const homeLabels={
 en:["Try Guided (shorter)","Back to Full","Turn off saving and delete Guided progress","Turn on Guided saving"],
 lv:["Izmēģināt īsāko vadīto anketu","Atpakaļ uz pilno anketu","Izslēgt saglabāšanu un dzēst vadītās anketas progresu","Ieslēgt vadītās anketas saglabāšanu"],
 ru:["Попробовать короткую анкету","Вернуться к полной анкете","Отключить сохранение и удалить прогресс короткой анкеты","Включить сохранение короткой анкеты"],
 uk:["Спробувати коротку анкету","Повернутися до повної анкети","Вимкнути збереження й видалити перебіг короткої анкети","Увімкнути збереження короткої анкети"],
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
function mount(host,bank,reportAssets,guided,initialLanguage){
const E=GuidedEngine;

const finishInvitation={
 en:"Whatever your answers, consider bringing your report to a mental health professional. It can help you start the conversation.",
 lv:"Neatkarīgi no atbildēm apsveriet iespēju parādīt pārskatu psihiskās veselības speciālistam. Tas var palīdzēt sākt sarunu.",
 ru:"Какими бы ни были ваши ответы, вы можете показать отчёт специалисту по психическому здоровью. Это может помочь начать разговор.",
 uk:"Незалежно від ваших відповідей, ви можете показати звіт фахівцеві з психічного здоров’я. Це може допомогти розпочати розмову.",
};
const previewReportLabels={en:"Preview doctor’s report",lv:"Ārstam paredzētā pārskata priekšskatījums",ru:"Предпросмотр отчёта для врача",uk:"Перегляд звіту для лікаря"};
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
en:["Full guided questionnaire","Private test preview","Try it with made-up answers. Nothing is saved or sent. This preview does not diagnose or assess risk.","Start guided","Show all eligible questions","Back","Continue","Prefer not to answer","Would you like more questions about this topic?","Ask the follow-ups","Move to the next topic","Your walkthrough is complete","Answered","Declined","Not answered","Start over","Please select a valid answer combination, or decline.","Support","Edit topic choices","Add another medication","No name or personal details are needed for testing."],
lv:["Pilnā vadītā anketa","Privāts izmēģinājums","Izmantojiet izdomātas atbildes. Nekas netiek saglabāts vai nosūtīts. Šī versija nenosaka diagnozi un nevērtē risku.","Sākt vadīto anketu","Rādīt visus atbilstošos jautājumus","Atpakaļ","Turpināt","Nevēlos atbildēt","Vai vēlaties vairāk jautājumu par šo tēmu?","Rādīt papildjautājumus","Pāriet pie nākamās tēmas","Izmēģinājums ir pabeigts","Atbildēti","Atteikti","Bez atbildes","Sākt no jauna","Izvēlieties derīgu atbilžu kombināciju vai atsakieties atbildēt.","Atbalsts","Mainīt tēmu izvēli","Pievienot vēl vienas zāles","Izmēģinājumam nav vajadzīgs vārds vai citi personas dati."],
ru:["Полная анкета с уточняющими вопросами","Закрытая тестовая версия","Используйте вымышленные ответы. Ничего не сохраняется и не отправляется. Эта версия не ставит диагноз и не оценивает риск.","Начать анкету","Показать все подходящие вопросы","Назад","Продолжить","Предпочитаю не отвечать","Хотите ответить на дополнительные вопросы по этой теме?","Показать дополнительные вопросы","Перейти к следующей теме","Тестовый проход завершён","С ответом","Отказ от ответа","Без ответа","Начать заново","Выберите допустимое сочетание ответов или откажитесь отвечать.","Поддержка","Изменить выбор темы","Добавить ещё один препарат","Для теста не нужны имя или другие личные данные."],
uk:["Повна анкета з уточнювальними запитаннями","Приватна тестова версія","Використовуйте вигадані відповіді. Нічого не зберігається й не надсилається. Ця версія не ставить діагноз і не оцінює ризик.","Почати анкету","Показати всі доречні запитання","Назад","Продовжити","Не хочу відповідати","Хочете відповісти на додаткові запитання з цієї теми?","Показати додаткові запитання","Перейти до наступної теми","Тестове проходження завершено","З відповіддю","Відмова від відповіді","Без відповіді","Почати знову","Оберіть допустиме поєднання відповідей або відмовтеся відповідати.","Підтримка","Змінити вибір тем","Додати ще один препарат","Для тесту не потрібні ім’я чи інші особисті дані."]};
let lang=initialLanguage,state={answers:{},depth:{},mode:"guided"},current=null,screen="home",draft=[],textDraft="",meds=[];
const main=host.querySelector("[data-guided-main]"),locale=host.querySelector("[data-guided-language]");
locale.value=lang;
const t=i=>L[lang][i];
const device=GuidedDevice(bank,E,Object.keys(L));
const privacy={
 en:["Use made-up answers only. This preview does not diagnose or assess risk.","This review build saves progress on this browser only. Nothing is sent.","This copy does not save progress. You can still complete the questionnaire in this session.","Resume guided test","Delete saved test progress","Delete the saved guided test from this browser?","The local save is unavailable or changed in another tab. Reload before continuing."],
 lv:["Izmantojiet tikai izdomātas atbildes. Šī versija nenosaka diagnozi un nevērtē risku.","Šis izmēģinājums saglabā apstiprinātās atbildes tikai šajā pārlūkā. Nekas netiek nosūtīts.","Šī kopija nesaglabā progresu.","Turpināt izmēģinājumu","Dzēst saglabāto progresu","Vai dzēst saglabāto izmēģinājumu no šī pārlūka?","Saglabātie dati nav pieejami vai ir mainīti citā cilnē. Pārlādējiet lapu."],
 ru:["Используйте только вымышленные ответы. Эта версия не ставит диагноз и не оценивает риск.","Подтверждённые ответы сохраняются только в этом браузере. Ничего не отправляется.","В этой копии прогресс не сохраняется.","Продолжить тест","Удалить сохранённый прогресс","Удалить сохранённый тест из этого браузера?","Сохранённые данные недоступны или изменились в другой вкладке. Перезагрузите страницу."],
 uk:["Використовуйте лише вигадані відповіді. Ця версія не ставить діагноз і не оцінює ризик.","Підтверджені відповіді зберігаються лише в цьому браузері. Нічого не надсилається.","Ця копія не зберігає перебіг.","Продовжити тест","Видалити збережені відповіді","Видалити збережений тест із цього браузера?","Збережені дані недоступні або змінилися в іншій вкладці. Перезавантажте сторінку."]
};
const outcomeLabels={
 en:["Answered","Questions declined","Follow-up questions declined","Not asked","Asked but unanswered"],
 lv:["Atbildēts","Izlaistie jautājumi","Izlaistie papildjautājumi","Netika jautāts","Jautāts, bet nav atbildēts"],
 ru:["Отвечено","Вопросы пропущены","Уточнения пропущены","Не спрашивалось","Вопрос был задан, но ответа нет"],
 uk:["Є відповідь","Запитання пропущено","Уточнення пропущено","Не запитувалося","Запитання було, але відповіді немає"],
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
 lv:"Redzama jūsu iepriekšējā atbilde. Apstipriniet to vai izvēlieties citu.",
 ru:"Показан ваш предыдущий ответ. Подтвердите его или выберите другой.",
 uk:"Показано вашу попередню відповідь. Підтвердьте її або виберіть іншу."
};
function select(id,remember=false){current=id;if(id&&!id.startsWith("depth-"))(state.seen??={})[id]=true;screen=id?"flow":"done";const a=state.answers[id]??state.draftAnswers?.[id];draft=a?.thoughtHistory==="past-only"?["E"]:[...(a?.codes??[])];textDraft=a?.value??"";meds=(a?.entries??[]).map(x=>({...x}));if(remember)device.save(state,lang,current);render();}
function move(dir,remember=false){const p=path(),i=p.findIndex(x=>x.id===current);if(dir<0&&i===0){screen="home";render();return;}select(p[i+dir]?.id??null,remember);}
function proceed(answer){
 const old=path();
 const resolved=old.findIndex(x=>x.id===current);
 state.answers[current]=answer;if(state.draftAnswers)delete state.draftAnswers[current];retainHiddenAsDrafts();
 const p=path(),now=p.findIndex(x=>x.id===current),next=now>=0?p[now+1]:old.slice(resolved+1).find(x=>p.some(y=>y.id===x.id));
 select(next?.id??null,true);
}
function pickDepth(value){const x=path().find(k=>k.id===current);state.depth[x.module]=value;retainHiddenAsDrafts();move(1,true);}
// Preview-only wording. The current-risk engine still receives the original answer code.
const thoughtCopy={
 en:["Have you had thoughts of suicide, either now or in the past?","No, never","Not right now, but I’ve had these thoughts before.","Yes, right now"],
 lv:["Vai jums pašlaik vai agrāk ir bijušas domas par pašnāvību?","Nē, nekad","Šobrīd nē, bet agrāk man ir bijušas šādas domas.","Jā, šobrīd"],
 ru:["Возникали ли у вас мысли о самоубийстве сейчас или раньше?","Нет, никогда","Сейчас нет, но раньше у меня были такие мысли.","Да, прямо сейчас"],
 uk:["Чи виникали у вас думки про самогубство зараз або раніше?","Ні, ніколи","Зараз ні, але раніше в мене були такі думки.","Так, просто зараз"]
};
const introduction={
 en:["Before you begin","This questionnaire helps you prepare for a conversation with a mental health professional. We start with a direct question about suicide or self-harm because your safety matters. Your answer helps us skip follow-up questions that don’t apply to you. You can skip any question.","I understand"],
 lv:["Pirms sākat","Šī anketa palīdz sagatavoties sarunai ar psihiskās veselības speciālistu. Sākam ar tiešu jautājumu par pašnāvību vai kaitējuma nodarīšanu sev, jo jūsu drošība ir svarīga. Jūsu atbilde palīdz izlaist papildjautājumus, kas uz jums neattiecas. Varat izlaist jebkuru jautājumu.","Es saprotu"],
 ru:["Перед началом","Эта анкета поможет вам подготовиться к разговору со специалистом по психическому здоровью. Мы начинаем с прямого вопроса о самоубийстве или причинении вреда себе, потому что ваша безопасность важна. Ваш ответ поможет пропустить уточняющие вопросы, которые к вам не относятся. Вы можете пропустить любой вопрос.","Я понимаю"],
 uk:["Перш ніж почати","Ця анкета допоможе вам підготуватися до розмови з фахівцем із психічного здоров’я. Ми починаємо з прямого запитання про самогубство або завдання собі шкоди, бо ваша безпека важлива. Ваша відповідь допоможе пропустити уточнювальні запитання, які вас не стосуються. Ви можете пропустити будь-яке запитання.","Я розумію"]
};
function start(mode){state={answers:{},depth:{},mode};select(path()[0]?.id);}
function requestStart(mode){
 if(document.getElementById("guided-welcome-notice"))return;
 const [title,message,accept]=introduction[lang];
 const dialog=n("dialog",null,{id:"guided-welcome-notice","aria-labelledby":"welcome-title","aria-describedby":"welcome-message"});
 const heading=n("h2",title,{id:"welcome-title",tabindex:"-1"});
 const wording=n("p",message,{id:"welcome-message"});
 const ok=button(accept,()=>{dialog.close();start(mode);},true);
 const back=button(t(5),()=>dialog.close());
 dialog.append(heading,wording,ok,back);
 dialog.addEventListener("close",()=>dialog.remove(),{once:true});
 host.append(dialog);dialog.showModal();heading.focus();
}
function medicineControl(parent){
 const labels=bank.ui[lang].medicine;
 if(!meds.length)meds.push({});
 const rows=n("div");parent.append(rows);
 function fill(){
  rows.replaceChildren();
  meds.forEach((value,i)=>{
   const fields=n("fieldset");fields.append(n("legend",labels.entry.replace("{number}",String(i+1))));
   for(const [key,name] of Object.entries(labels.fields)){
    const label=n("label",name,{class:"write"}),input=n("input",null,{type:"text",maxlength:"200",autocomplete:"off"});
    input.value=value[key]??"";input.oninput=()=>value[key]=input.value;label.append(input);fields.append(label);
   }
   fields.append(button(labels.remove,()=>{meds.splice(i,1);fill();}));rows.append(fields);
  });
 }
 fill();
 parent.append(button(t(19),()=>{if(meds.length<12){meds.push({});fill();}}));
}
function render(){
 document.documentElement.lang=lang;
 document.title=t(0);
 host.querySelector("[data-guided-brand]").textContent=t(1);
 host.querySelector("[data-guided-back]").textContent=homeLabels[lang][1];
 const ui=bank.ui[lang],pvt=privacy[lang];main.replaceChildren();
 const section=n("section"),label=(str,cls)=>n("p",str,{class:cls??"sub"});
 const end=n("details");end.append(n("summary",t(17)),label(ui.emergencyBody),label(ui.supportBody));main.append(section,end);
 const head=(text)=>{const h=n("h1",text,{tabindex:"-1"});section.append(h);return h;};
 if(screen==="home"){
  head(t(0));section.append(label(pvt[0]),label(pvt[device.enabled()?1:2]));
  const saved=device.resume();
  if(saved){
   const resume=button(pvt[3],()=>{
    const s=device.resume();if(!s){render();return;}
    ({state,lang}=s);locale.value=lang;select(s.current);
   },true);
   resume.id="guided-resume";section.append(resume);
  }else if(!device.hasRaw())section.append(button(t(3),()=>requestStart("guided"),true));

 }else if(screen==="done"){
  head(t(11));
  const states=Object.values(E.outcome(bank,state)), summary=n("ul",null,{class:"sub"});
  ["answered","declined","follow-up-declined","not-asked","unanswered"].forEach((key,i)=>{
   summary.append(n("li",outcomeLabels[lang][i]+": "+states.filter(s=>s===key).length));
  });
  section.append(summary,n("p",finishInvitation[lang],{id:"finish-specialist-invitation"}),button(previewReportLabels[lang],()=>{screen="report";render();},true));
  section.append(button(t(18),()=>select(path().find(x=>x.kind==="depth")?.id??path().at(-1)?.id)),button(t(5),()=>{screen="home";render();}));
 }else if(screen==="report"){
  const {questions,answers,presentation}=GuidedReleaseReport.make(E,bank,reportAssets,state,lang);
  const output=n("article");output.innerHTML=QuestionnaireReports.doctorMarkup(questions,answers,lang,reportAssets.ui[lang],presentation);
  section.append(output,button(t(5),()=>{screen="done";render();}));
 }else{
  const p=path(),x=p.find(a=>a.id===current);if(!x){select(p.find(s=>!state.answers[s.id])?.id);return;}
  const title=bank.titles[lang][x.module];
  section.dataset.step=x.id;section.append(label(title,"eyebrow"));
  if(x.kind==="depth"){
   head(t(8));section.append(button(t(9),()=>pickDepth(true),true),button(t(10),()=>pickDepth(false)));
  }else{
   const q=x.q,local=q.translations[lang],aid=QuestionnaireScreens.guidance(q,local,ui);
   const thought=x.id==="M06_01"?thoughtCopy[lang]:null;
   const questionTitle=thought?.[0]??local.title;
   head(questionTitle);if(state.draftAnswers?.[q.id])section.append(label(reconfirmNote[lang]));
   if(local.time&&!thought)section.append(label(aid.month?ui.recallMonth28:local.time));
   if(local.help)section.append(label(local.help));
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
     };
     row.append(input,n("span",c+" · "+(thoughtLabels[c]??aid.labels?.[i]??local.choices[c]??c)));opts.append(row);
    });
    if(aid.exact){
     const ranges=n("details"),list=n("ul");q.choiceCodes.forEach(c=>list.append(n("li",local.choices[c])));
     ranges.append(n("summary",ui.frequencyOriginalRanges),list);section.append(ranges);
    }
    section.append(opts,warning,button(t(6),()=>{
     const pastOnly=thought&&draft.length===1&&draft[0]==="E";
     const codes=pastOnly?["A"]:[...draft];
     if(!E.codesValid(q,codes)){warning.textContent=t(16);return;}
     const answer={kind:"choice",codes};
     if(thought&&codes[0]==="A")answer.thoughtHistory=pastOnly?"past-only":"never";
     proceed(answer);
    },true));
   }else if(q.type==="medicineList"){
    section.append(label(t(20)));medicineControl(section);
    section.append(button(t(6),()=>{const entries=meds.filter(x=>Object.values(x).some(v=>v.trim()));proceed(entries.length?{kind:"medicineList",entries:entries.map(x=>({...x}))}:{kind:"skip"});},true));
   }else{
    section.append(label(t(20)));const input=n("input",null,{type:"text",maxlength:"200",autocomplete:"off",placeholder:local.title,"aria-label":local.title});
    input.value=textDraft;input.oninput=()=>textDraft=input.value;
    section.append(input,button(t(6),()=>proceed(textDraft.trim()?{kind:"shortText",value:textDraft}:{kind:"skip"}),true));
   }
   if(q.type!=="choice"||!q.choiceCodes.some(c=>q.answerStatus?.[c]==="refused")){
    section.append(button(t(7),()=>proceed({kind:"skip"})));
   }
  }
  section.append(button(t(5),()=>move(-1)));
 }
 const tail=n("div",null,{class:"guided-save-controls"});
  if(device.available()){
   const toggle=button(homeLabels[lang][device.enabled()?2:3],()=>{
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
}
locale.onchange=()=>{lang=locale.value;if(screen==="flow"||screen==="done")device.save(state,lang,current);render();};
render();

 return {show(){render();},language(){return lang;}};
}
function boot(){
 const full=document.getElementById("app"),data=JSON.parse(document.getElementById("questionnaire-data").textContent);
 if(!full||!data.guided)return;
 const host=document.createElement("div");
 host.id="guided-app";host.hidden=true;
 host.innerHTML='<header><span data-guided-brand></span><label>🌐 <select data-guided-language aria-label="Language"><option value="lv">Latviešu</option><option value="en">English</option><option value="ru">Русский</option><option value="uk">Українська</option></select></label></header><main data-guided-main></main><footer><button type="button" data-guided-back></button><span class="creator-credit"><a href="https://paegle.dev/" target="_blank" rel="noopener noreferrer" referrerpolicy="no-referrer">paegle.dev</a> · 2026</span></footer>';
 full.after(host);
 let mode=null,previous=null;
 function entry(){
  const start=full.querySelector('[data-act="start"]');
  if(!start||start.parentElement.querySelector('[data-guided-open]'))return;
  const link=document.createElement("button");link.type="button";link.dataset.guidedOpen="";
  const lang=full.querySelector("#language")?.value||"lv";
  link.textContent=homeLabels[lang][0];
  link.onclick=()=>{
   previous={lang:document.documentElement.lang,title:document.title};
   full.hidden=true;host.hidden=false;
   if(!mode)mode=mount(host,guidedBank(data),data,data.guided,lang);
   else mode.show();
  };
  start.after(link);
 }
 host.querySelector("[data-guided-back]").onclick=()=>{
  host.hidden=true;full.hidden=false;
  if(previous){document.title=previous.title;document.documentElement.lang=previous.lang;}
  full.querySelector('[data-guided-open]')?.focus();
 };
 new MutationObserver(entry).observe(full,{childList:true});
 entry();
}
boot();
})(globalThis);
