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
        def check_partial(export_title):
            page.evaluate("""() => {
              HTMLAnchorElement.prototype.click = function() { window.draft = this.href; };
              window.print = () => window.printCalled = true;
            }""")
            page.locator("article:visible").evaluate("""article => {
              const panel=article.parentElement.querySelector('.report-actions');
              panel.querySelector('[data-act=send]').click();
              panel.querySelector('[data-act=print]').click();
            }""")
            text = page.evaluate("new URL(window.draft).searchParams.get('body')")
            assert text.splitlines()[0] == export_title + " · Partial report"
            assert page.evaluate("window.printCalled")
            assert "https://" not in text and "Please take this seriously" not in text
            page.emulate_media(media="print")
            assert page.inner_text("body").split() == text.split()
            page.emulate_media(media="screen")
            page.evaluate("window.draft = ''; window.printCalled = false")
            return text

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
        popup = page.locator("#visit-safety[open]")
        act("weekly")
        advance(1000)
        assert step() == "danger"
        act("seen")
        assert popup.is_visible()
        advance(1650)
        assert step() == "danger"
        click("#visit-mute")
        advance(999)
        assert step() == "danger"
        advance(1)
        assert step() == "poison"
        act("seen")
        assert not popup.count()
        act("finishEarly")
        advance(1500)
        assert not popup.count() and page.locator("article [role=status]").count()
        observer = check_partial("Observer report")
        assert page.inner_text("[data-entry=poison] dt") in observer
        act("resumeEarly")
        act("absent")
        act("seen")
        assert not popup.count()
        act("reset")
        act("yesClear")
        act("me")
        assert toggle.get_attribute("aria-checked") == "true"
        click("#guided-app section .primary")
        radio = lambda code: click(f'#guided-app input[value="{code}"]')
        radio("A")
        assert not popup.count()
        radio("E")
        assert popup.is_visible() and step() == "M06_01"
        assert popup.locator("button").all_inner_texts() == ["Close", "Don’t show again this session"]
        assert "mental health professional" in popup.inner_text()
        assert popup.evaluate("p=>p.scrollWidth<=p.clientWidth && p.contains(document.activeElement)")
        advance(1600)
        assert step() == "M06_01"
        click("#visit-close")
        assert not popup.count()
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
        radio("B")
        assert popup.is_visible() and step() == "M06_02"
        page.keyboard.press("Escape")
        assert not popup.count() and step() == "M06_02"
        click("#guided-app [data-finish-early]")
        advance(1300)
        assert not popup.count() and "Please take this seriously" not in page.inner_text("article")
        assert "reports having had them in the past" in page.inner_text("article")
        assert page.locator("article hr ~ p").count() == 2
        assert "reports having had them in the past" in check_partial("Self-report")
        click("#guided-app [data-resume-early]")
        assert step() == "M06_02"
        radio("C")
        assert popup.is_visible()
        click("#visit-mute")
        radio("A")
        radio("B")
        assert not popup.count()
        click("#guided-app [data-finish-early]")
        assert not popup.count()
        click("#guided-app [data-resume-early]")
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
        act("me")
        click("#guided-resume")
        # A reload starts with reminders enabled, even when resuming an old answer.
        click("#guided-app [data-finish-early]")
        assert popup.is_visible()
        click("#visit-close")
        assert not errors, errors
        browser.close()
        print("PASS immediate reminders, close, mute, reset, resume, one-second timing and early reports")


if __name__ == "__main__":
    main()
