"use strict";
const assert=require("node:assert/strict");
require("../../src/app/observer/safety.js");
const {value}=VisitSafety;
const choice=(id,codes,thoughtHistory)=>value(id,{kind:"choice",codes:[...codes],thoughtHistory});
assert.equal(choice("M06_01","A","never"),false);
assert.equal(choice("M06_01","A","past-only"),true);
for(const [id,yes,no] of [
 ["M02_09","BCD","A"],["M06_01","BC","AD"],["M06_02P","BC","AD"],
 ["M06_03","AC","BD"],["M06_04","B","AD"],["M06_11","AC","BD"],
 ["M06_23","BC","AD"],["M06_26","ABCD","EFG"],["M06_27","ABCDE","FGH"],
 ["M06_10","BC","AD"],["M18_18","H","ABCDEJK"],["M18_20","BC","AD"],
 ["M18_30","BCD","AEF"],["M19_08","CH","AJK"],["M21_15","B","AD"],
 ["M27_16","BC","ADE"],["M31_19","C","ABDEF"],["M31_09","B","AD"],
 ["M47_05","B","AD"],["M30_13","","B"],["M30_22","B","AD"]
]){
 for(const c of yes)assert.equal(choice(id,c),true,id+c);
 for(const c of no)assert.equal(choice(id,c),false,id+c);
 for(const kind of ["skip","decline","text"])assert.equal(value(id,{kind,value:"harm"}),false);
}
assert.equal(choice("M18_18","BH"),true);
for(const id of ["passive","active","plan","imminent","youngDeath","injury","orders","hurt","fear","attempt","safeNow"]){
 assert.equal(value(id,"seen"),true,id);
 for(const c of [undefined,"absent","refuse","unsure"])assert.equal(value(id,c),false);
}
for(const id of ["memory","focus","social","voices","@attempt","example","weight"])assert.equal(value(id,"seen"),false);
console.log("PASS selected answers only, reversed safety responses, refusal, history and observer values");
