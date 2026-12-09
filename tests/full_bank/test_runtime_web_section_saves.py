"""Every hosted section uses browser autosave, without offering a JSON download."""
from playwright.sync_api import sync_playwright
from browser_helpers import launch
import build_questionnaire as build

URL = "https://questionnaire.paegle.dev/questionnaire/"
PROGRESS = "paegle-questionnaire-progress-v1"
html = build.make_html()
with sync_playwright() as pw:
    browser = launch(pw)
    for locale in ("en", "lv", "ru", "uk"):
        context = browser.new_context(viewport={"width": 390, "height": 844})
        context.route(URL, lambda route: route.fulfill(content_type="text/html; charset=utf-8", body=html))
        page = context.new_page()
        downloads = []
        page.on("download", lambda item: downloads.append(item.suggested_filename))
        page.goto(URL)
        page.select_option("#language", locale)
        page.locator('[data-act="start"]').click()
        page.locator('[data-act="all"]').click()
        drive = """({key, pauseAtFirst}) => {
          const btn = name => document.querySelector('[data-act="' + name + '"]');
          const seen = [];
          for (let i=0; i<800; i++) {
            const question = document.querySelector(".question[data-question]");
            if (!question) throw Error("Expected question");
            const id = question.dataset.question;
            btn("skip").click();
            const filePrompt = btn("saveAndContinue");
            if (filePrompt) throw Error("JSON file prompt after " + id);
            const next = btn("continueSection");
            if (!next) continue;
            const saved = JSON.parse(localStorage.getItem(key));
            if (!saved?.recovery?.answers[id]) throw Error("Missing browser save after " + id);
            seen.push({id, next: saved.recovery.currentId, finished: saved.finished});
            if (pauseAtFirst) return seen;
            next.click();
            if (saved.finished) return seen;
            if (document.querySelector(".question").dataset.question !== saved.recovery.currentId)
              throw Error("Incorrect next question after " + id);
          }
          throw Error("Did not finish");
        }"""
        first = page.evaluate(drive, {"key": PROGRESS, "pauseAtFirst": True})
        assert len(first) == 1 and not first[0]["finished"]
        page.reload()
        page.locator('[data-act="continueDevice"]').click()
        assert page.locator(".question").get_attribute("data-question") == first[0]["next"]
        result = first + page.evaluate(drive, {"key": PROGRESS, "pauseAtFirst": False})
        assert len(result) == 15 and len({step["id"] for step in result}) == 15, (locale, result)
        assert not any(step["finished"] for step in result[:-1]) and result[-1]["finished"]
        page.reload()
        page.locator('[data-act="continueDevice"]').click()
        assert not page.locator(".question").count()
        assert not page.locator('[data-act="saveAndContinue"]').count()
        assert downloads == [], (locale, downloads)
        context.close()
    browser.close()
print("PASS: 15 hosted section endings in each of four languages, no JSON download, final resume.")
