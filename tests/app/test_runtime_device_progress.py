"""Verify default-on isolated browser saves without health data network requests."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"full_bank"))
from browser_helpers import act, choose, launch, qid
from runtime_fixture import make_fixture, build

html = build.make_html(make_fixture())
dedicated = "https://questionnaire.paegle.dev/questionnaire/"
shared = "https://janisp123.github.io/mental-health-questionnaire/questionnaire/"
progress = "paegle-questionnaire-progress-v1"
with sync_playwright() as pw:
    browser = launch(pw)
    ctx = browser.new_context(viewport={"width":320,"height":680})
    requests, errors = [], []
    def route(request):
        requests.append((request.request.method, request.request.url, request.request.post_data))
        if request.request.is_navigation_request() and request.request.url in [dedicated,shared]:
            request.fulfill(content_type="text/html; charset=utf-8",body=html)
        else:
            request.abort()
    ctx.route("**/*",route)
    def visit(url):
        page=ctx.new_page()
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.on("dialog",lambda d:d.accept())
        page.goto(url)
        return page
    page=visit(dedicated)
    page.select_option("#language","en")
    assert page.get_by_text("Answers save in this browser, not online.",exact=False).is_visible()
    assert page.locator('[data-act="toggleDeviceSaving"]').inner_text()=="Turn off autosave"
    assert page.evaluate("(key)=>localStorage.getItem(key)", progress) is None
    act(page,"start")
    page.locator('[data-module="S01"]').check()
    act(page,"confirm")
    choose(page,"B")
    assert qid(page)=="SYN_02"
    stored=page.evaluate("(key)=>JSON.parse(localStorage.getItem(key))",progress)
    assert stored["recovery"]["answers"]["SYN_01"]["codes"]==["B"]
    assert "feedback" not in stored["recovery"]
    page.close()
    page=visit(dedicated)
    assert page.locator('[data-act="continueDevice"]').inner_text()=="Continue"
    assert not page.locator(".question").count()
    act(page,"continueDevice")
    assert qid(page)=="SYN_02"
    choose(page,"A")
    act(page,"save")
    assert qid(page)=="SYN_03"
    stale=visit(dedicated)
    act(stale,"continueDevice")
    stale.locator('[data-act="skip"]').wait_for()
    page.reload()
    act(page,"deleteDeviceProgress")
    assert page.evaluate("(key)=>localStorage.getItem(key)",progress) is None
    act(stale,"skip")
    assert stale.evaluate("(key)=>localStorage.getItem(key)",progress) is None
    page.reload()
    page.select_option("#language","en")
    assert not page.locator('[data-act="continueDevice"]').count()
    assert page.locator('[data-act="toggleDeviceSaving"]').inner_text()=="Turn on autosave"
    act(page,"start")
    page.locator('[data-module="S01"]').check()
    act(page,"confirm")
    choose(page,"A")
    assert page.evaluate("(key)=>localStorage.getItem(key)",progress) is None
    page.locator('[data-act="skip"]').click()
    assert page.locator('[data-act="continueSection"]').is_visible()
    assert not page.locator('[data-act="saveAndContinue"]').count()
    assert page.get_by_text("Answers aren’t saved in this browser.", exact=True).is_visible()
    assert page.evaluate("(key)=>localStorage.getItem(key)", progress) is None
    other=visit(shared)
    assert not other.locator(".device-progress").count()
    act(other,"start")
    other.locator('[data-module="S01"]').check()
    act(other,"confirm")
    choose(other,"B")
    assert other.evaluate("(key)=>localStorage.getItem(key)",progress) is None
    assert all(method=="GET" and url in (dedicated,shared) and body is None for method,url,body in requests), requests
    assert not errors, errors
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    browser.close()
print("PASS: default-on isolated autosave, reload/resume, delete/opt-out, stale tab and shared-origin protection.")
