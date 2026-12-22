"""Browser regression for the unpublished, source-built Guided candidate."""
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_helpers import launch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from build_questionnaire import build_bundle, make_html

host = "https://questionnaire.paegle.dev"
new_key = "paegle-questionnaire-guided-progress-v1"
full_key = "paegle-questionnaire-progress-v1"
html = make_html(build_bundle(ROOT / "src/questionnaire/candidates/v0.2.30-guided.json"))
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    path = Path(tmp) / "candidate.html"
    path.write_text(html, encoding="utf-8")
    browser = launch(pw)
    for code, begin, advance in [
        ("en", "Start the questionnaire", "Continue"),
        ("lv", "Sākt vadīto anketu", "Turpināt"),
        ("ru", "Начать анкету", "Продолжить"),
        ("uk", "Почати анкету", "Продовжити"),
    ]:
        page = browser.new_page(viewport={"width": 393, "height": 873}, offline=True)
        page.set_default_timeout(6000)
        page.goto(path.as_uri())
        page.select_option("[data-guided-language]", code)
        guided = page.locator("#guided-app")
        guided.get_by_role("button", name=begin, exact=True).click()
        assert guided.locator("[data-step]").get_attribute("data-step") == "M06_01"
        # Check the real report renderer against the text of the Guided question.
        first_title = guided.locator("main h1").inner_text()
        report_check = page.evaluate("""({locale})=>{
          const bank=JSON.parse(document.getElementById("questionnaire-data").textContent);
          const policy={...bank.guided.policy,groups:bank.groups};
          return [["A","never"],["A","past-only"],["B"],["C"],["D"]].map(([code,history])=>{
           const record={kind:"choice",codes:[code],...(history?{thoughtHistory:history}:{})};
           const result=GuidedReleaseReport.make(GuidedEngine,policy,bank,{mode:"guided",answers:{M06_01:record},depth:{},seen:{M06_01:true}},locale);
           const q=result.questions.find(x=>x.id==="M06_01")?.translations[locale];
           const box=document.createElement("div");
           box.innerHTML=QuestionnaireReports.doctorMarkup(result.questions,result.answers,locale,bank.ui[locale],result.presentation);
           return {title:q?.title??null,time:q?.time??null,text:box.textContent,label:q?.choices[code]??null,outcome:result.outcomes.M06_01};
          });
        }""", {"locale": code})
        for row in report_check[:4]:
            assert row["title"] == first_title, (code, row)
            assert row["time"] == "", (code, row)
            assert first_title in row["text"] and row["label"] in row["text"], (code, row)
        assert len({row["label"] for row in report_check[:4]}) == 4
        refusal = report_check[4]
        assert refusal["outcome"] == "declined" and refusal["title"] == first_title
        assert first_title in refusal["text"] and refusal["label"] in refusal["text"]
        guided.locator('input[value="E"]').check()
        guided.get_by_role("button", name=advance, exact=True).click()
        assert guided.locator("[data-step]").get_attribute("data-step") == "M06_02"
        assert not guided.locator("dialog[open]").count()
        assert not guided.locator("#guided-toggle-save,.private-storage-warning").count()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert page.locator("[data-guided-language]").input_value() == code
        guided.locator('input[value="B"]').check()
        guided.get_by_role("button", name=advance, exact=True).click()
        assert guided.locator("[data-step]").get_attribute("data-step") == "M06_02P"
        assert not guided.locator("dialog[open],#support-message,details[open]").count()
        assert guided.locator("section h1").evaluate("e => e === document.activeElement")
        guided.locator("details summary").first.click()
        expected = page.evaluate("l=>JSON.parse(document.querySelector('#questionnaire-data').textContent).ui[l].emergencyBody", code)
        assert expected in guided.locator("details[open]").inner_text()
        assert not page.locator('[data-guided-back],[data-guided-open],[data-act=start]').count()
        page.close()

    ctx = browser.new_context(viewport={"width":393,"height":873})
    page = ctx.new_page()
    page.set_default_timeout(6000)
    requests, errors = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: requests.append(r.url))
    ctx.route(host + "/**", lambda r: r.fulfill(body=html,content_type="text/html; charset=utf-8"))
    ctx.route(lambda url: not url.startswith(host + "/"), lambda r: r.abort())
    page.goto(host + "/questionnaire/")
    page.select_option("[data-guided-language]", "en")
    guided = page.locator("#guided-app")
    guided.get_by_role("button", name="Start the questionnaire", exact=True).click()
    # Full progress is an untouched marker while exercising Guided and reloading.
    page.evaluate("(k)=>localStorage.setItem(k,'full-fixture')", full_key)
    guided.evaluate("""g=>{
      const button=label=>[...g.querySelectorAll('main section button')].find(x=>x.textContent===label);
      const id=()=>g.querySelector('[data-step]').dataset.step;
      const choose=c=>{g.querySelector('input[value="'+c+'"]').click();button('Continue').click()};
      for(let n=0;id()!=='M06_06'&&n<100;n++){
       const skip=button('Prefer not to answer');
       if(skip)skip.click();
       else {const x=[...g.querySelectorAll('input[name=choice]')].at(-1);choose(x.value)}
      }
      if(id()!=='M06_06')throw Error('parent not reached');
      choose('B');if(id()!=='M06_07')throw Error('follow-up not reached');
      choose('B');button('Back').click();button('Back').click();
      choose('A');button('Back').click();choose('B');
      if(id()!=='M06_07')throw Error('follow-up not reopened');
    }""")
    get = lambda: page.evaluate("(k)=>JSON.parse(localStorage.getItem(k))", new_key)
    assert "M06_07" not in get()["answers"]
    assert get()["draftAnswers"]["M06_07"]["codes"] == ["B"]
    page.reload()
    page.select_option("[data-guided-language]","en")
    guided.locator("#guided-resume").click()
    assert guided.locator('input[value="B"]').is_checked()
    assert "M06_07" not in get()["answers"]
    guided.get_by_role("button", name="Continue", exact=True).click()
    assert get()["answers"]["M06_07"]["codes"] == ["B"]
    assert "M06_07" not in get()["draftAnswers"]
    page.once("dialog", lambda d:d.accept())
    guided.locator("#guided-toggle-save").click()
    assert get() is None
    # Opting out clears stored data without discarding the answers in this session.
    guided.evaluate("""g=>{
      const button=label=>[...g.querySelectorAll('main section button')].find(x=>x.textContent===label);
      for(let n=0;!g.querySelector('#finish-specialist-invitation')&&n<800;n++){
       const skip=button('Prefer not to answer'), depth=button('Move to the next topic');
       if(skip)skip.click();
       else if(depth)depth.click();
       else {
        const input=[...g.querySelectorAll('input[name=choice]')].at(-1);
        if(!input)throw Error('Missing answer at '+g.querySelector('[data-step]')?.dataset.step);
        input.click();button('Continue').click();
       }
      }
      if(!g.querySelector('#finish-specialist-invitation'))throw Error('Guided did not complete');
    }""")
    guided.get_by_role("button", name="Preview the report for your doctor", exact=True).click()
    report = guided.locator("article")
    q_title = page.locator("#questionnaire-data").evaluate("""el=>JSON.parse(el.textContent).groups
        .flatMap(g=>g.questions).find(q=>q.id==='M06_07').translations.en.title""")
    assert q_title in report.inner_text()
    assert get() is None
    assert page.evaluate("(k)=>localStorage.getItem(k)",full_key) == "full-fixture"
    assert not errors, errors
    assert all(r == host + "/questionnaire/" for r in requests), requests
    browser.close()
print("PASS: Guided-only UI in four locales and file mode; isolated browser saves, draft reconfirmation, and opt-out.")
