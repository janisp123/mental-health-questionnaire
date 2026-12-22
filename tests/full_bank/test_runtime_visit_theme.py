"""Both visit routes share a colour preference, independent of answers."""
from playwright.sync_api import sync_playwright
from browser_helpers import launch
from build_questionnaire import build_visit_html

URL = "https://questionnaire.paegle.dev/questionnaire/"
LABELS = {
    "lv": ("Tumšais režīms", "Gaišais režīms"),
    "en": ("Dark mode", "Light mode"),
    "ru": ("Тёмная тема", "Светлая тема"),
    "uk": ("Темна тема", "Світла тема"),
}


def check(page, lang, dark):
    button = page.get_by_role("button", name=LABELS[lang][int(dark)], exact=True)
    assert button.is_visible(), (lang, dark)
    assert button.bounding_box()["height"] >= 44
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    mode = page.locator("main:visible").evaluate("el => getComputedStyle(el).colorScheme")
    assert mode == ("dark" if dark else "light"), mode
    return button


def main():
    html = build_visit_html()
    with sync_playwright() as pw:
        browser = launch(pw)
        for lang in LABELS:
            page = browser.new_page(viewport={"width": 320, "height": 720})
            page.set_default_timeout(3000)
            page.route("**/*", lambda route: route.fulfill(content_type="text/html", body=html)
                       if route.request.url == URL else route.abort())
            page.goto(URL)
            page.select_option("#observe select.lang", lang)
            check(page, lang, False).press("Enter")
            check(page, lang, True)
            page.reload()
            check(page, "lv", True)
            page.select_option("#observe select.lang", lang)
            page.click("[data-act=other]")
            page.click("[data-act=child]")
            page.click("[data-act=next]")
            page.fill(".age input", "12")
            check(page, lang, True).click()
            assert page.input_value(".age input") == "12"
            check(page, lang, False).click()
            assert page.evaluate("Object.values(localStorage)") == ["dark"]
            page.reload()
            page.select_option("#observe select.lang", lang)
            page.click("[data-act=me]")
            check(page, lang, True)
            page.click("#guided-app section .primary")
            answer = page.locator("#guided-app input[type=radio]").first
            answer.check()
            check(page, lang, True).click()
            assert answer.is_checked()
            check(page, lang, False).click()
            page.emulate_media(media="print")
            assert not page.locator("header:visible").count()
            assert page.locator("section").evaluate("el=>getComputedStyle(el).backgroundColor") == "rgb(255, 255, 255)"
            page.close()
        page = browser.new_page()
        page.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
        page.route(URL, lambda route: route.fulfill(content_type="text/html", body=html))
        page.goto(URL)
        check(page, "lv", False).click()
        check(page, "lv", True)
        browser.close()
        print("PASS visit theme in all languages, both routes, narrow screens, printing and storage restrictions")


if __name__ == "__main__":
    main()
