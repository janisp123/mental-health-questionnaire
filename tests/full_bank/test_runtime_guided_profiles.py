"""Fictional routing fixtures. No clinical classification or real responses."""
import json
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser_helpers import launch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from build_questionnaire import build_bundle, make_html

cases = json.loads(Path(__file__).with_name("guided_fictional_cases.json").read_text(encoding="utf-8"))
assert len({c["name"] for c in cases}) == len(cases) == 60
html = make_html(build_bundle(ROOT / "src/questionnaire/candidates/v0.2.30-guided.json"))
# Each case specifies facts and forbidden questions independently of routing.
# Unspecified responses are skipped, never guessed negative. Exercise real controls,
# the entire route and the final doctor-facing HTML, not just the engine's predictions.
walk = r"""
({lang, profile}) => {
 const data=JSON.parse(document.getElementById("questionnaire-data").textContent);
 const by=new Map(data.groups.flatMap(g=>g.questions).map(q=>[q.id,q]));
 const app=document.querySelector("#guided-app");
 const check=(ok,message)=>{if(!ok)throw Error(lang+" "+profile.name+" / "+message)};
 const find=selector=>app.querySelector(selector);
 const language=find("select");
 language.value=lang;
 language.dispatchEvent(new Event("change"));
 find("section .primary").click();
 const seen=new Set(), expected=new Map();
 let skippedTitle=null;
 while(find("[data-step]")){
  const section=find("[data-step]"),id=section.dataset.step;
  check(!seen.has(id)&&seen.size<800,"loop at "+id);
  check(!profile.forbidden.includes(id),"unexpected "+id);
  seen.add(id);
  if(id.startsWith("depth-")){
   section.querySelectorAll("button")[id==="depth-"+profile.decline?1:0].click();
   continue;
  }
  const q=by.get(id),title=section.querySelector("h1").textContent;
  const code=profile.facts[id], labels=[];
  if(profile.empty===id)skippedTitle=title;
  if(!code)section.querySelector("[data-skip]").click();
  else if(code==="!"){
   const decline=section.querySelector("[data-decline]");
   labels.push(decline.textContent);decline.click();
  }else{
   const tr=data.guided.overrides[id]?.translations?.[lang]??{};
   for(const c of code){
    const option=section.querySelector('input[value="'+c+'"]');
    check(option,"missing choice "+id+" "+c);
    option.click();
    if(id==="M06_01"&&("AEB").includes(c)){
     // History uses two display options sharing a legacy response code.
     // The separate report test checks both labels and the correct timeframe.
     if(c==="B")labels.push(GuidedReleaseReport.thoughtPrompt(lang)[3]);
    }else labels.push((tr.choices??q.translations[lang].choices)[c]);
   }
   section.querySelector(".primary").click();
  }
  if(code)expected.set(id,{title:data.presentation.questions[id]?.labels?.[lang]||title,labels});
  check(!find("dialog[open],#support-message,details[open]"),"interruption after "+id);
 }
 check(find("#finish-specialist-invitation"),"did not finish");
 if(profile.decline)check(seen.has("depth-"+profile.decline),"no opportunity to decline");
 if(profile.empty)check(!!skippedTitle,"skip not reached");
 check(["M06_01","M06_02","M06_02P","M06_03","M06_04","M06_05","M06_06","M06_08",
        "M06_13","M06_23","M06_26","M02_09","M18_20","M30_13","M30_24","M30_25",
        "M15_19","M31_09","M31_10","M27_16","M21_15"].every(id=>seen.has(id)),"safety omission");
 find("section .primary").click();
 const rows=[...find("article").querySelectorAll("hr ~ p")].map(p=>p.textContent);
 for(const id of Object.keys(profile.facts)){
  check(expected.has(id),"missed "+id);
  const {title,labels}=expected.get(id);
  check(rows.some(row=>row.startsWith(title)&&labels.every(x=>x&&row.includes(x))),"report lost "+id);
 }
 check(rows.length===expected.size,"unexpected or missing report item "+rows.length+" / "+expected.size);
 if(skippedTitle)check(!rows.some(row=>row.startsWith(skippedTitle)),"skipped item included");
 check(!find("dialog[open],#support-message,details[open]"),"unexpected final prompt");
 check(document.documentElement.scrollWidth<=innerWidth,"report overflow");
 return seen.size;
}
"""
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    path = Path(tmp) / "short.html"
    path.write_text(html, encoding="utf-8")
    browser = launch(pw)
    for lang in ["en", "lv", "ru", "uk"]:
        page = browser.new_page(viewport={"width": 360, "height": 800}, offline=True)
        errors, requests, sizes = [], [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: requests.append(r.url))
        page.on("dialog", lambda dialog: (errors.append("unexpected dialog"), dialog.dismiss()))
        page.goto(path.as_uri())
        for i, case in enumerate(cases):
            if i:
                # The report's Back button returns to the summary, then Back returns home.
                page.evaluate("""()=>{document.querySelector("article + button").click();
                    [...document.querySelectorAll("main section button")].at(-1).click()}""")
            sizes.append(page.evaluate(walk, {"lang": lang, "profile": case}))
        assert not errors and all(r == path.as_uri() for r in requests), (errors, requests)
        print(f"PASS {lang} {len(cases)} journeys, {min(sizes)}–{max(sizes)} steps", flush=True)
        page.close()
    browser.close()
