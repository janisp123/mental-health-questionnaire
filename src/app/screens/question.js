/* Question card markup; state transitions stay in the runtime. */
(function (root) {
"use strict";
const screens = root.QuestionnaireScreens = root.QuestionnaireScreens || {};
// Label-only aids for reviewed, non-safety scales. Do not edit the bank or report meanings.
// Fail closed if a question's source bins, unit, or recall window change.
const frequencyFamilies = [
 {id:"28", ids:new Set(["M17_02","M43_01","M43_02","M43_03","M11_02","M11_03","M11_04","M11_05","M11_06","M12_01","M12_02","M12_03","M12_04","M12_05","M46_07","M46_08","M32_21","M32_27","M19_01","M20_03","M28_01","M09_02","M41_04","M42_02","M42_03","M42_04","M02_14","M22_01","M22_02","M22_03","M03_10","M04_02","M04_07","M18_01","M18_02","M18_03"]), time:"The past 28 days.", bins:[/^(?:on )?no days$/, "on 1-3 days","on 4-10 days","on 11-20 days","on 21-28 days"]},
 {id:"14", ids:new Set(["M02_18"]), time:"Over the past 2 weeks.", bins:["no days","on 1-3 days","on 4-7 days","on 8-11 days","on 12-14 days"]},
 {id:"7", ids:new Set(["M13_14"]), time:"The past 7 days.", bins:["on no days","on 1-2 days","on 3-4 days","on 5-6 days","on all 7 days"]},
 {id:"Week", ids:new Set(["M15_05","M15_21"]), time:"The last 3 months.", bins:[/^(?:on no days|i did not drink alcohol during these 3 months)$/, "less than 1 day per week",/^(?:on )?1-2 days per week$/, /^(?:on )?3-4 days per week$/, /^(?:on )?5-7 days per week$/]},
];
const normalized=s=>String(s??"").trim().toLowerCase().replace(/[–−]/g,"-").replace(/\.$/,"");
function frequencyAids(q,t,ui){
 if(q.type!=="choice"||q.multi||q.safetyRequired||!ui.frequencyEstimate||!ui.frequencyOriginalRanges)return null;
 const en=q.translations.en;
 const family=frequencyFamilies.find(f=>f.ids.has(q.id)&&f.time===en?.time);
 if(!family)return null;
 const codes=["A","B","C","D","E"],labels=ui["frequency"+family.id];
 if(!Array.isArray(labels)||labels.length!==codes.length||!labels.every(x=>typeof x==="string"&&x.trim()))return null;
 if(!codes.every((code,i)=>{
   const source=normalized(en?.choices?.[code]),expected=family.bins[i],local=t.choices?.[code];
   return q.choiceCodes[i]===code&&typeof local==="string"&&local.trim()&&(typeof expected==="string"?source===expected:expected.test(source))&&
     JSON.stringify(source.match(/\d+/g))===JSON.stringify(normalized(local).match(/\d+/g));
 }))return null;
 return {family:family.id,codes,labels};
}
const impactItems=new Set(["M23_01","M23_02","M23_03","M23_04","M23_05","M16_12","M11_14","M12_12","M46_06","M22_12","M21_12","M18_12"]);
const impactCodes=["A","B","C","D","E"];
const impactOriginal=["not at all","a little","moderately","severely","very severely"];
const month28Windows=new Set(["the past 28 days","pēdējās 28 dienas","pēdējās 28 dienās","последние 28 дней","за последние 28 дней","за останні 28 днів"]);
function impactAids(q,t,ui){
 if(!impactItems.has(q.id)||q.type!=="choice"||q.multi||q.safetyRequired||q.translations.en?.time!=="The past 28 days."||!month28Windows.has(normalized(t.time)))return null;
 const examples=ui.impactExamples;
 if(!Array.isArray(examples)||examples.length!==impactCodes.length||!impactCodes.every((code,i)=>
   q.choiceCodes[i]===code && normalized(q.translations.en?.choices?.[code])===impactOriginal[i] &&
   typeof t.choices?.[code]==="string" && t.choices[code].trim() && typeof examples[i]==="string" && examples[i].trim()
 ))return null;
 return {codes:impactCodes,labels:impactCodes.map((code,i)=>t.choices[code].trim().replace(/\.$/,"")+". "+examples[i])};
}
screens.question = function ({q,state,ui,queue,group,escape,label,btn,renderFeedback,renderMedicine}) {
 const t=q.translations[state.lang],idx=queue.findIndex(x=>x.id===q.id);
 const scale=frequencyAids(q,t,ui),impact=impactAids(q,t,ui),answerAid=scale??impact;
 const scaleHint=scale?'<p class="muted" data-frequency-estimate="'+scale.family+'">'+escape(ui.frequencyEstimate)+'</p>':"";
 const exactRanges=scale?'<details class="frequency-ranges"><summary>'+escape(ui.frequencyOriginalRanges)+'</summary><ul>'+scale.codes.map(code=>'<li>'+escape(t.choices[code])+'</li>').join("")+'</ul></details>':"";
 const showMonth=(scale?.family==="28"||impact)&&month28Windows.has(normalized(t.time))&&ui.recallMonth28;
 const time=t.time?'<p class="muted">'+escape(showMonth?ui.recallMonth28:t.time)+'</p>':"";
 const help=t.help?'<p class="help">'+escape(t.help)+'</p>':"";
 const selectionHint=q.multi?'<p class="muted selection-hint">'+label(q.maxChoices?"multiMaxHint":"multiHint").replace("{count}",escape(q.maxChoices))+'</p>':"";
 let options="";
 if(q.type==="medicineList")options=renderMedicine();
 else if(q.type==="shortText")options='<label class="field-label">'+label("enterText")+' <input id="shortText" autocomplete="off" type="text" maxlength="200" value="'+escape(state.draft.value||"")+'"></label><p class="muted">'+label("optionalText")+'</p>';
 else options='<fieldset><legend class="sr-only">'+escape(t.title)+'</legend>'+
  q.choiceCodes.map(key=>{
    const checked=(state.draft.codes||[]).includes(key),kind=q.multi?"checkbox":"radio";
    return '<label class="choice"><input type="'+kind+'" name="answer" value="'+escape(key)+'"'+(checked?" checked":"")+'> <span>'+escape(answerAid?.labels[answerAid.codes.indexOf(key)]??t.choices[key]??key)+'</span>'+(checked?'<span class="choice-checkmark" aria-hidden="true">✓</span>':"")+'</label>';
  }).join("")+'</fieldset>';
 const flagged=!!state.feedback[q.id];
 const feedbackControl='<div class="question-title-row"><h2 tabindex="-1" id="question-heading">'+escape(t.title)+'</h2><button type="button" class="feedback-flag" data-act="feedback" aria-label="'+label("feedbackFlag")+'" aria-expanded="'+state.feedbackOpen+'" title="'+label("feedbackFlag")+'">⚑</button></div>';
 return '<section class="card question" data-question="'+escape(q.id)+'"><div class="muted">'+escape(group)+' · '+(idx+1)+'/'+queue.length+(flagged?' · '+label("feedbackFlagged"):"")+'</div>'+feedbackControl+renderFeedback()+time+help+scaleHint+selectionHint+options+exactRanges+
 '<p class="muted">'+label(q.multi||q.type==="shortText"||q.type==="medicineList"?"saveWarning":"autoHint")+'</p>'+(q.multi||q.type==="shortText"||q.type==="medicineList"?btn("save","next","primary"):"")+
 '<div class="actions">'+btn("skipSection","skipSection")+btn("end","skipRest")+'</div></section>';
};
})(globalThis);
