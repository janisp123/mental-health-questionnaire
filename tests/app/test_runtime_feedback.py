"""Focused browser check for feedback independence, recovery, and removal."""
import tempfile
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "full_bank"))
from browser_helpers import act, backup, choose, launch, open_page, restore
from runtime_fixture import write_fixture, LOCALES


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    html_path = Path(tmp) / "synthetic.html"
    write_fixture(html_path)
    browser = launch(pw)
    page, errors, network = open_page(browser, html_path)
    ui = page.locator("#questionnaire-data").evaluate("el => JSON.parse(el.textContent).ui")
    for locale in LOCALES:
        page.select_option("#language", locale)
        assert page.locator("#project-updates").count() == 0
        assert page.locator("#app-version").inner_text() == "synthetic-test"
        assert page.get_by_text(ui[locale]["privacy"], exact=True).is_visible()
        assert page.locator('[data-act="start"]').is_visible()
        assert page.locator('footer details').count() == 5
        guide = page.locator('#questionnaire-guide')
        guide.locator('summary').click()
        assert guide.locator('a').count() == 2
        assert guide.locator('a').nth(0).get_attribute('href') == 'https://questionnaire.paegle.dev/questionnaire/'
        assert guide.locator('a').nth(1).get_attribute('href') == 'https://drive.google.com/drive/folders/1BUlc5W7tRw06JOUE250wCuTe-1ick9xb'
        for width in (320, 390, 1280):
            page.set_viewport_size({'width':width,'height':844})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.locator('footer a[href^="mailto:"]').count() == 0
        assert "test@example.invalid" not in page.locator("footer").text_content()
        assert page.locator('footer [data-project-source]').count() == 0
        credit = page.locator('footer .creator-credit a')
        assert credit.count() == 1
        assert credit.inner_text() == 'paegle.dev'
        assert credit.get_attribute('href') == 'https://paegle.dev/'
        assert credit.get_attribute('target') == '_blank'
        assert {'noopener', 'noreferrer'} <= set((credit.get_attribute('rel') or '').split())
        assert credit.get_attribute('referrerpolicy') == 'no-referrer'
    page.select_option("#language", "en")
    page.locator('[data-act="start"]').click()
    page.locator('[data-module="S01"]').check()
    page.locator('[data-act="confirm"]').click()
    choose(page, "A")
    act(page, "previous")
    act(page, "feedback")
    page.locator('[data-feedback-reason="question"]').check()
    page.locator('[data-feedback-reason="answer:B"]').check()
    page.locator("#feedback-comment").fill("Synthetic feedback only")
    act(page, "feedbackContinue")

    saved = backup(page)
    assert saved["answers"]["SYN_01"]["codes"] == ["A"]
    assert saved["feedback"]["SYN_01"]["reasons"] == ["question", "answer:B"]
    assert saved["feedback"]["SYN_01"]["comment"] == "Synthetic feedback only"
    restore(page, saved)
    restored = backup(page)
    assert restored["answers"] == saved["answers"]
    assert restored["feedback"] == saved["feedback"]

    act(page, "previous")
    act(page, "feedback")
    act(page, "removeFeedback")
    removed = backup(page)
    assert "SYN_01" not in removed["feedback"]
    assert removed["answers"]["SYN_01"]["codes"] == ["A"]
    act(page, "results")
    assert page.locator('footer a[href^="mailto:"]').count() == 0
    assert "test@example.invalid" not in page.locator("footer").text_content()
    assert page.locator('[data-act="feedbackReport"]').count() == 0
    act(page, "doctor")
    preview = page.locator(".report-preview")
    assert preview.is_visible()
    assert "Option A" in preview.inner_text()
    assert "Synthetic feedback only" not in preview.inner_text()
    assert page.locator('[data-act="print"]').is_visible()
    assert page.locator('[data-act="feedbackReport"]').count() == 0
    act(page, "resultScreen")
    assert page.locator('[data-act="doctor"]').is_visible()
    assert not errors, errors
    assert not network, network
    browser.close()

print("PASS: synthetic feedback saves independently, round-trips, and can be removed.")
