/* A value belongs to a specific answer. Never total these or use the editorial
   report order to decide whether to show the private safety reminder. */
(function(root){
"use strict";
const selfCodes={
 // Current safety, past thoughts, self-injury and attempts. Safety questions
 // include uncertainty about current safety, and some are reverse phrased.
 M02_09:"BCD", M06_01:"BC", M06_02:"BC", M06_02P:"BC", M06_03:"AC",
 M06_04:"B", M06_05:"B", M06_06:"B", M06_07:"ABCDE", M06_08:"B", M06_09:"ABCDE",
 M06_10:"BC", M06_11:"AC", M06_13:"BC", M06_14:"B", M06_15:"BC",
 M06_16:"ABCDEFG", M06_19:"BCDE", M06_20:"BCDE", M06_21:"B", M06_22:"ABCDE",
 M06_23:"BC", M06_25:"A", M06_26:"ABCD", M06_27:"ABCDE",
 // Threats, violence, unwanted thoughts of harm, loss of control and injury.
 M10_20:"B", M15_37:"B", M18_06:"B", M18_07:"B", M18_08:"B",
 M18_13:"B", M18_14:"ABCDE", M18_15:"ABC", M18_17:"B", M18_18:"FGH",
 M18_19:"B", M18_20:"BC", M18_22:"ABCDE", M18_23:"BCD", M18_24:"BCDE",
 M18_27:"B", M18_28:"B", M18_29:"B", M18_30:"BCD", M18_31:"ABCD",
 M18_32:"ABCD", M18_33:"BC", M18_34:"ABCD", M18_35:"ABCD", M18_36:"B",
 // Safety at home, care of others, commands, consent and direct danger.
 M19_07:"B", M19_08:"BCDEFGHI", M19_13:"ABCD", M19_14:"B", M19_15:"B",
 M21_15:"BC", M27_16:"BC", M29_08:"B", M30_22:"B", M31_09:"BC", M31_10:"BC", M31_18:"B",
 M31_19:"C", M31_20:"ABC", M32_36:"FGI", M32_42:"FGI", M40_02:"D",
 M47_02:"BC", M47_05:"BC", M48_01:"C", M48_03:"BC"
};
const observations=new Set([
 "danger","poison","imminent","babySafe","passive","active","plan",
 "youngDeath","toy","words","injury","unknownHurt","attempt","recentAttempt",
 "burden","farewell","immediate","harms","unsafe","afraid","control","coerce",
 "safeNow","bully","runaway","ongoing","dangerous","orders","fear","anger","hurt",
 "fearContact","dangerUse"
]);
function value(id,answer){
 if(answer==="seen")return observations.has(id);
 if(answer?.kind!=="choice"||!Object.hasOwn(selfCodes,id))return false;
 if(id==="M06_01"&&answer.thoughtHistory==="past-only"&&answer.codes[0]==="A")return true;
 return answer.codes.some(code=>selfCodes[id].includes(code));
}
// Scoped to this questionnaire. Never write a dismissal into saved progress.
let muted=false;
function reset(){muted=false;}
function show(copy,who){
 if(muted)return;
 const previous=document.getElementById("visit-safety");
 if(previous?.open)return;
 previous?.remove();
 const dialog=document.createElement("dialog");
 dialog.id="visit-safety";
 dialog.setAttribute("aria-labelledby","visit-safety-title");
 dialog.setAttribute("aria-describedby","visit-danger visit-concern visit-action visit-limits");
 function add(tag,id,text){
  const node=document.createElement(tag);node.id=id;node.textContent=text;
  dialog.append(node);return node;
 }
 const heading=add("h2","visit-safety-title",copy.warningTitle);
 heading.tabIndex=-1;heading.autofocus=true;
 add("p","visit-danger",copy.warningEmergency);
 add("p","visit-concern",copy.warningConcern);
 add("p","visit-action",copy[who]);
 add("p","visit-limits",copy.warningLimits);
 const origin=document.activeElement;
 function dismiss(quiet){
  if(quiet)muted=true;
  if(typeof dialog.close==="function")dialog.close();
  dialog.remove();
  if(origin?.isConnected)origin.focus({preventScroll:true});
  dialog.dispatchEvent(new Event("visit-dismiss"));
 }
 const close=add("button","visit-close",copy.warningClose);
 close.type="button";close.onclick=()=>dismiss(false);
 const mute=add("button","visit-mute",copy.warningMute);
 mute.type="button";mute.onclick=()=>dismiss(true);
 dialog.oncancel=event=>{event.preventDefault();dismiss(false);};
 document.body.append(dialog);
 if(typeof dialog.showModal==="function")dialog.showModal();
 else {
  dialog.setAttribute("open","");
  dialog.setAttribute("role","dialog");
  dialog.style.position="fixed";
  dialog.style.inset="0";
  dialog.style.zIndex="100";
 }
 heading.focus();dialog.scrollTop=0;
}
root.VisitSafety={value,show,reset};
})(globalThis);
