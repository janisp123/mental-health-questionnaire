"""Regression coverage for manual answers, timed moves and early report previews."""
from browser_helpers import launch
from build_questionnaire import build_visit_html
from playwright.sync_api import sync_playwright

URL = "https://questionnaire.paegle.dev/questionnaire/"


def main():
    html = build_visit_html()
    with sync_playwright() as pw:
        browser = launch(pw)
        page = browser.new_page(viewport={"width": 320, "height": 730})
        page.set_default_timeout(3000)
        page.route("**/*", lambda route: route.fulfill(content_type="text/html", body=html)
                   if route.request.url == URL else route.abort())
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.clock.install(time="2026-12-22T01:00:00Z")
        page.goto(URL)
        page.clock.pause_at("2026-12-22T01:01:00Z")
        advance = page.clock.fast_forward
        toggle = page.get_by_role("switch", name="Auto-continue")
        page.select_option("#observe .lang", "en")
        assert toggle.is_visible() and toggle.get_attribute("aria-checked") == "false"
        click = lambda selector: page.locator(selector).first.evaluate("e => e.click()")
        act = lambda name: click(f'#observe [data-act="{name}"]')
        step = lambda: page.locator("section:visible").evaluate("el=>el.dataset.question || el.dataset.step")
        act("other")
        act("child")
        advance(1200)
        assert step() == "relation"
        toggle.evaluate("e=>e.click()")
        act("parent")
        advance(600)
        act("friend")
        advance(999)
        assert step() == "relation" and page.get_attribute("[data-act=friend]", "aria-pressed") == "true"
        advance(1)
        assert step() == "age"
        page.fill(".age input", "32")
        advance(1500)
        assert step() == "age"
        act("next")
        act("refuse")
        act("finishEarly")
        advance(1500)
        assert page.locator("article [data-entry]").count() == 3
        assert page.inner_text('[data-entry=relation] dd') == "A friend"
        assert "Prefer not to answer" in page.inner_text("article")
        assert not page.locator("[data-entry=contact]").count()
        act("resumeEarly")
        assert step() == "gender"
        act("unknown")
        act("skip")
        advance(1600)
        assert step() == "contact"
        act("reset")
        act("yesClear")
        act("me")
        assert toggle.get_attribute("aria-checked") == "true"
        click("#guided-app section .primary")
        radio = lambda code: click(f'#guided-app input[value="{code}"]')
        radio("E")
        advance(999)
        assert step() == "M06_01"
        assert page.is_checked('#guided-app input[value="E"]')
        advance(1)
        assert step() == "M06_02"
        click("#guided-app input[type=radio]")
        toggle.evaluate("e=>e.click()")
        advance(1250)
        assert step() == "M06_02"
        toggle.evaluate("e=>e.click()")
        click("#guided-app input[type=radio]:not(:checked)")
        click("#guided-app [data-finish-early]")
        advance(1300)
        popup = page.locator("#visit-safety[open]")
        assert popup.count() == 1 and popup.locator("#visit-action").inner_text() in page.inner_text("body")
        assert popup.locator("h2").inner_text() not in page.inner_text("article")
        page.keyboard.press("Escape")
        assert not popup.count()
        assert "reports having had them in the past" in page.inner_text("article")
        assert page.locator("article hr ~ p").count() == 2
        click("#guided-app [data-resume-early]")
        assert step() == "M06_02"
        page.evaluate("""() => {
          const app=document.querySelector('#guided-app');
          for(let i=0; i<500 && !app.querySelector('input[type=checkbox]'); ++i) {
            (app.querySelector('[data-skip]') || app.querySelector('section .primary')).click();
          }
        }""")
        multi = step()
        click("#guided-app input[type=checkbox]")
        advance(1300)
        assert multi == step()
        page.reload()
        page.select_option("#observe .lang", "en")
        assert toggle.get_attribute("aria-checked") == "true"
        assert not errors, errors
        browser.close()
        print("PASS one-second timing, corrected selection, manual mode, opposing actions, partial reports and multi-choice")


if __name__ == "__main__":
    main()
