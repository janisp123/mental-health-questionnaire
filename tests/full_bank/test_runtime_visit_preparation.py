"""Offline regression for both visit preparation routes. All answers are synthetic."""
import os
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_helpers import launch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from build_questionnaire import build_visit_html

# Reuse the completed reports. Never open a real mail client or print dialog.
DELIVERY = r"""
() => {
  let draft = '', prints = 0;
  HTMLAnchorElement.prototype.click = function() { draft = this.href; };
  window.print = () => ++prints;
  window.checkDelivery = app => {
    const buttons = app.querySelectorAll('.report-buttons button');
    if (buttons.length !== 2 || draft || prints) throw Error('unexpected report action');
    const article = app.querySelector('article');
    const data = JSON.parse(document.getElementById('questionnaire-data').textContent);
    const lang = document.documentElement.lang, tr = data.observer.strings[lang];
    const self = app.id === 'guided-app';
    const rows = self ? [...article.querySelectorAll('hr ~ p')].map(p => p.innerText) :
      [...article.querySelectorAll('[data-entry]')].map(row =>
        [...row.querySelectorAll('dt')].map(dt => dt.textContent + ' ' + dt.nextElementSibling.textContent).join(' · '));
    if (!rows.length) throw Error('missing test answers');
    buttons[0].click();
    const url = new URL(draft);
    const text = url.searchParams.get('body').replace(/\r\n/g, '\n');
    if (url.protocol !== 'mailto:' || url.pathname || !url.searchParams.get('subject') ||
        [...url.searchParams.keys()].join() !== 'subject,body' ||
        app.querySelector('.report-copy textarea').value !== text) throw Error('incomplete or misdirected draft');
    const ui = data.ui[lang];
    for (const blocked of ['https://',tr.brand,tr.now,tr.guide,tr.source,tr.period,tr.empty,tr.limits,
         tr.partialNote,tr.screenOnly,tr.emergency,tr.safetyHelp,tr.warningTitle,
         ui.doctorDisclaimer,ui.omissionNote,ui.reportOrderNote]) {
      if (blocked && text.includes(blocked)) throw Error('screen content leaked to draft');
    }
    const header = [self ? tr.selfHeader : tr.observerHeader];
    if (article.querySelector('.partial-note')) header.push(tr.partialHeader);
    if (!self) header.push(tr.periodHeader);
    const lines = text.split('\n');
    if (lines.shift() !== header.join(' · ') || lines.length !== rows.length)
      throw Error('incorrect answer count or source');
    if (self) {
      const q = data.groups.flatMap(g=>g.questions).find(q=>q.id==='M19_08').translations[lang];
      if (!text.includes(q.title.split('?')[0]+'?') || !text.includes(q.time.split('. ')[0]) ||
          text.includes(q.title) || text.includes(q.time) || !text.includes(q.choices.K))
        throw Error('question instructions or missing answer');
    } else if (lines.some((line,i)=>line!==rows[i])) throw Error('incorrect observation');
    window.lastDraft = text;
    buttons[1].click();
    if (prints !== 1) throw Error('missing print');
    draft = ''; prints = 0;
  };
}
"""

# Exercise rendered controls, not routing helpers. Cases deliberately name both
# required and forbidden questions independently of the bundled age/gate rules.
OBSERVER = r"""
lang => {
  const app = document.querySelector('#observe');
  const self = document.querySelector('#guided-app');
  const find = css => app.querySelector(css);
  const tr = JSON.parse(document.getElementById('questionnaire-data').textContent).observer.strings[lang];
  const note = 'Visit fixture <b>literal</b> &bcc=invalid #1 + 📝 "quote"';
  const step = () => find('[data-question]')?.dataset.question;
  function check(ok, message) {
    if (!ok) throw Error(lang + ' / ' + (step() || 'summary') + ' / ' + message);
  }
  let expectedNotice, notices;
  function dismiss(expected) {
    const popup = document.querySelector('#visit-safety[open]');
    check(Boolean(popup) === Boolean(expected), 'unexpected safety reminder state');
    if (!popup) return;
    check(popup.querySelector('h2').textContent === tr.warningTitle &&
          popup.querySelector('#visit-action').textContent === tr[expected] &&
          !find('article') && popup.contains(document.activeElement) &&
          popup.querySelector('#visit-close').textContent===tr.warningClose &&
          popup.querySelector('#visit-mute').textContent===tr.warningMute &&
          popup.scrollWidth<=popup.clientWidth, 'incorrect reminder');
    popup.querySelector('#visit-close').click();
    check(!document.querySelector('#visit-safety[open]'), 'close failed');
  }
  function click(key) {
    const button = find('[data-act="' + key + '"]');
    check(button && button.getClientRects().length, 'missing action ' + key);
    const previous=step();
    button.click();
    if (document.querySelector('#visit-safety[open]')) {
      check(step()===previous, 'moved before dismiss');
      const shouldWarn = (key==='seen' && ['words','passive','attempt','active','immediate'].includes(previous)) ||
        (previous==='@attempt' && key==='today');
      check(shouldWarn, 'unexpected trigger');
      dismiss(expectedNotice);
      notices.push(previous);
    }
    if (button.matches('button.choice') && button.isConnected) find('[data-act=next]').click();
  }
  function setAge(value, unit='years') {
    const select = find('.age select'), input = find('.age input');
    select.value = unit;
    select.dispatchEvent(new Event('change'));
    input.value = value;
    input.dispatchEvent(new Event('input'));
    click('next');
  }
  function start(value, relation='child', unit='years') {
    check(self.hidden && !app.hidden && find('h1').textContent === tr.welcome, 'wrong start');
    expectedNotice=value!==null && (unit==='months'?value<216:value<18)?'warningChild':'warningObserver';
    notices=[];
    click('other');
    check(step() === 'relation', 'missing relationship');
    click(relation);
    check(step() === 'age', 'missing age');
    if (value === null) click('unknown');
    else setAge(value, unit);
    check(step() === 'gender', 'missing gender');
  }
  const row = key => find('article [data-entry="' + key + '"]');
  const reportHas = key => find('article').innerText.includes(tr[key]);
  function edit(key) {
    click('edit');
    find('[data-edit="' + key + '"]').click();
    check(step() === key, 'wrong edit target ' + key);
  }
  function reset() {
    click('reset');
    click('yesClear');
    check(!app.textContent.includes(note) && find('[data-act=other]'), 'observer not cleared');
  }
  function finish(answers, required, forbidden) {
    const defaults = {gender:'unknown', contact:'weekly', duration:'recent',
                      frequency:'once', settings:'online', impact:'absent'};
    const sent = new Map(), route = [];
    while (step()) {
      const key = step();
      check(!route.includes(key) && route.length < 180, 'repeated question');
      route.push(key);
      const heading = key === '@attempt' ? 'attemptWhen' : key[0] === '@' ? 'timing' : key;
      check(find('h2').textContent === tr[heading], 'wrong heading');
      if (key[0] === '@') {
        check(find('.panel').innerText.includes(tr[key.slice(1)]), 'timing missing source');
        if (key === '@attempt')
          check(find('.panel').innerText.includes(tr.attemptTimeHint), 'missing event time hint');
      }
      check(!document.querySelector('dialog[open]'), 'unexpected modal');
      check(document.documentElement.scrollWidth <= innerWidth, 'question overflow');
      if (key === 'example') {
        const input = find('textarea');
        input.value = note;
        input.dispatchEvent(new Event('input'));
        sent.set(key, note);
        click('report');
      } else {
        const code = answers[key] || defaults[key] || (key[0] === '@' ? 'week' : 'absent');
        if (code !== 'skip') sent.set(key, tr[code]);
        click(code);
      }
    }
    check(find('article.summary') && !reportHas('warningTitle') && reportHas('source'), 'missing observer attribution');
    for (const key of [...required, ...Object.keys(answers)])
      check(route.includes(key), 'missed ' + key);
    for (const key of forbidden)
      check(!route.includes(key) && !row(key), 'unexpected ' + key);
    const fields = [...sent.keys()].filter(k => k[0] !== '@');
    check(row('age') && row('relation') &&
          app.querySelectorAll('article [data-entry]').length === fields.length + 2, 'row count');
    for (const key of fields) {
      const item = row(key);
      check(item && item.querySelector('dt').textContent === tr[key], 'row missing ' + key);
      const values = [...item.querySelectorAll('dd')].map(e => e.textContent);
      const stamp = sent.get('@' + key);
      check(values[0] === sent.get(key) && values.length === (stamp ? 2 : 1), 'value ' + key);
      if (stamp) {
        const label = key === 'attempt' ? tr.attemptLabel : tr.when;
        check(item.querySelectorAll('dt')[1].textContent === label && values[1] === stamp,
              'wrong observation time ' + key);
      }
    }
    check(!find('article dd b') && !app.innerText.includes('undefined'), 'report rendering');
    check(document.documentElement.scrollWidth <= innerWidth, 'report overflow');
    return route;
  }

  click('other');
  click('finishEarly');
  check(find('[data-act=send]').disabled && find('[data-act=print]').disabled, 'empty export');
  reset();
  start(23, 'child', 'months');
  finish({}, ['babySafe','babyeat','loss'], ['school','work','youngDeath','active','example']);
  dismiss(null);
  check(reportHas('empty'), 'empty observation summary missing');
  reset();

  start(null, 'friend');
  finish({words:'seen', unknownHurt:'unsure'}, ['immediate'], ['school','work','babySafe']);
  dismiss(null);
  check(notices.join()==='words', 'missing immediate reminder '+notices);
  check(reportHas('safetyHelp'), 'missing unknown-age notice');
  reset();

  start(8);
  const route = finish({passive:'seen', active:'unsure', injury:'refuse', plan:'skip'},
                       ['school','attempt','immediate'], ['youngDeath','work','recentAttempt']);
  dismiss(null);
  check(notices.join()==='passive', 'missing immediate reminder '+notices);
  check(route.indexOf('immediate') === route.indexOf('@passive') + 1, 'delayed follow-up');
  window.checkDelivery(app);
  check(!row('plan') && reportHas('uncertain') && reportHas('declined'), 'skipped or declined');
  reset();

  start(65, 'parent');
  finish({memory:'seen'}, ['oldercare','fall','dailyMemory'], ['couple','school','post']);
  dismiss(null);
  reset();

  start(30, 'partner');
  finish({attempt:'seen', '@attempt':'older', active:'seen', immediate:'seen',
          withdraw:'seen', lowTime:'seen', couple:'seen'},
         ['work','recentAttempt','fearContact','cut'], ['school','toy','babySafe']);
  dismiss(null);
  check(notices.join()==='active,immediate,attempt', 'missing immediate reminder '+notices);
  check(reportHas('emergency') && reportHas('safetyHelp'), 'missing current notice');
  window.checkDelivery(app);
  edit('active');
  click('absent');
  dismiss(null);
  check(!row('immediate') && !row('active').querySelectorAll('dd')[1] &&
        !reportHas('emergency') && !reportHas('safetyHelp') && reportHas('pastHelp'),
        'stale current notice or timing');
  edit('@attempt');
  click('today');
  dismiss(null);
  check(notices.join()==='active,immediate,attempt,@attempt', 'missing immediate reminder '+notices);
  check(reportHas('emergency') && !reportHas('pastHelp') &&
        row('attempt').querySelectorAll('dd')[1].textContent === tr.today, 'event timing edit');
  window.checkDelivery(app);
  edit('withdraw');
  click('refuse');
  dismiss(null);
  check(!row('lowTime') && row('withdraw').querySelector('dd').textContent === tr.refuse,
        'stale follow-up or lost refusal');

  edit('age');
  for (const [n, unit] of [[-1,'years'], [0.5,'years'], [121,'years'], [24,'months']]) {
    setAge(n, unit);
    check(step() === 'age' && find('[role=alert]:not([hidden])'), 'invalid age accepted');
  }
  setAge(7);
  click('keep');
  dismiss(null);
  check(row('example') && row('couple') && reportHas('emergency'), 'cancel lost data');
  edit('age');
  setAge(7);
  click('change');
  check(step() === 'gender' && !find('[aria-pressed=true]'), 'age did not reset answers');
  finish({}, ['school','toy','youngDeath'], ['active','attempt','work','couple','example']);
  check(!app.textContent.includes(note) && !reportHas('emergency'), 'old answers after age edit');
  edit('relation');
  click('child');
  click('change');
  check(step() === 'age' && find('.age input').value === '', 'age survived change of person');
  reset();
}
"""

# Confirm that the original short route still reaches its own report, including
# an explicit refusal, without carrying an observation into the self-report.
SELF = r"""
lang => {
  const app = document.querySelector('#guided-app');
  const data = JSON.parse(document.getElementById('questionnaire-data').textContent);
  const facts = {M06_02:'A', M19_08:'K', M19_04:'B', M19_12:'C'};
  const expected = new Map(), visited = new Set();
  app.querySelector('section .primary').click();
  while (app.querySelector('[data-step]')) {
    const el = app.querySelector('[data-step]'), key = el.dataset.step;
    if (visited.has(key) || visited.size > 800) throw Error('repeated ' + key);
    visited.add(key);
    if (key.startsWith('depth-')) {
      el.querySelector('.primary').click();
    } else if (facts[key]) {
      const input = el.querySelector('input[value="' + facts[key] + '"]');
      const title = data.presentation.questions[key]?.labels?.[lang] || el.querySelector('h1').textContent;
      expected.set(key, [title, input.closest('label').innerText.trim()]);
      input.click();
      el.querySelector('.primary').click();
    } else el.querySelector('[data-skip]').click();
  }
  if (document.querySelector('dialog[open]')) throw Error('refusal triggered a safety reminder');
  if (!app.querySelector('#finish-specialist-invitation')) throw Error('self route incomplete');
  window.checkDelivery(app);
  const lines = [...app.querySelectorAll('article hr ~ p')].map(p => p.textContent);
  for (const key of Object.keys(facts)) {
    const pair = expected.get(key);
    if (!pair || !window.lastDraft.includes(pair[1]) || !lines.some(line => line.startsWith(pair[0]) && line.endsWith(pair[1])))
      throw Error(lang + ' self report missing ' + key);
  }
  if (lines.length !== expected.size || app.textContent.includes('Visit fixture'))
    throw Error('unexpected report item');
}
"""


def main():
    html = build_visit_html()
    mode = os.getenv("QUESTIONNAIRE_LOAD_MODE", "file")
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        path = Path(tmp) / "visit.html"
        path.write_text(html, encoding="utf-8")
        browser = launch(pw)
        for lang in ("lv", "en", "ru", "uk"):
            page = browser.new_page(offline=True, viewport={"width": 360, "height": 800})
            page.set_default_timeout(5000)
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("request", lambda r: errors.append(r.url) if r.url != path.as_uri() else None)
            page.on("dialog", lambda d: (errors.append("unexpected dialog"), d.dismiss()))
            if mode == "memory":
                page.set_content(html)
            else:
                page.goto(path.as_uri())
            page.select_option("#observe select.lang", lang)
            page.evaluate(DELIVERY)
            page.evaluate(OBSERVER, lang)
            if mode == "file":
                assert page.evaluate("[localStorage.length,sessionStorage.length]") == [0, 0]
            page.click("#observe [data-act=me]")
            assert page.locator("#guided-app [data-guided-language]").input_value() == lang
            page.click("#guided-app [data-act=return]")
            assert page.locator("#observe select.lang").input_value() == lang
            page.click("#observe [data-act=me]")
            page.evaluate(SELF, lang)
            assert not errors, (lang, errors)
            page.emulate_media(media="print")
            assert page.inner_text("body").split() == page.evaluate("window.lastDraft").split()
            page.close()
            print(f"PASS visit preparation {lang} ({mode})", flush=True)
        browser.close()


if __name__ == "__main__":
    main()
