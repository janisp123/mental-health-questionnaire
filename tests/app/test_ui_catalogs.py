"""Interface-label files stay structurally aligned without loading question content."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOCALES = ("lv", "en", "ru", *json.loads((ROOT / "src/questionnaire/build.json").read_text())["translationPacks"])

def catalog_path(stem, lang):
    return ROOT / "src/app/i18n" / f"{stem}.{lang}.json" if lang in ("lv", "en", "ru") else ROOT / "translations" / lang / f"{stem}.json"


def key_paths(value, prefix=""):
    paths = set()
    for key, child in value.items():
        path = f"{prefix}.{key}" if prefix else key
        paths.add(path)
        if isinstance(child, dict):
            paths.update(key_paths(child, path))
    return paths


for stem in ("ui", "medicine"):
    catalogs = {
        lang: json.loads(catalog_path(stem, lang).read_text(encoding="utf-8"))
        for lang in LOCALES
    }
    expected = key_paths(catalogs["lv"])
    for lang in LOCALES[1:]:
        actual = key_paths(catalogs[lang])
        assert actual == expected, (
            f"{stem}.{lang}.json catalog keys differ: "
            f"missing={sorted(expected - actual)}, extra={sorted(actual - expected)}"
        )

ui = {
    lang: json.loads(catalog_path("ui", lang).read_text(encoding="utf-8"))["strings"]
    for lang in LOCALES
}
assert all("chooseGuide" not in ui[lang] for lang in LOCALES)
for lang in LOCALES:
    assert not set(("chooseAll", "chooseOwn", "confirmSections", "clearSections", "countSkip", "countOpen", "noAuto", "selected", "notSelected")) & set(ui[lang])
support_phrases = {
    "lv": ("valsts", "pilsētas", "uzticamam vietējam"),
    "en": ("country or city", "trusted local service"),
    "uk": ("країни", "міста", "надійній місцевій"),
    "ru": ("страны", "города", "надёжной местной"),
}
privacy_phrases = {
    "lv": ("nav šifrēts", "personas datus", "klīniski validēta"),
    "en": ("not encrypted", "personal details", "not clinically validated"),
    "uk": ("не зашифрований", "персональних даних", "клінічної валідації"),
    "ru": ("не зашифрован", "личные сведения", "клиническую проверку"),
}
for lang in LOCALES:
    strings = ui[lang]
    assert "legalBody" in strings
    assert len(strings["notesHistory"]) == 10
    assert all(isinstance(note, str) and note for note in strings["notesHistory"])
    previous = json.loads((ROOT / "tests/fixtures/update-history-0.2.18.json").read_text())[lang]
    brief = strings["notesBriefHistory"]
    assert len(brief) == 10
    known_dates = {note: ("16.11.2026" if i < 4 else "15.11.2026" if i < 9 else "14.11.2026") for i, note in enumerate(previous)}
    for detail, short in zip(strings["notesHistory"], brief):
        date = re.match(r"\d{2}\.\d{2}\.\d{4}", detail)
        expected_date = date.group() if date else known_dates[detail]
        assert short[:10] == expected_date, "Brief summaries must keep actual record dates"
    assert all(re.fullmatch(r"\d{2}\.\d{2}\.\d{4} — .{1,65}", note) for note in brief)
    assert not any(key in strings for key in ("projectPlans", "projectPlanReview", "projectPlanLanguages"))
    assert "backupWarning" in strings and "sectionProgress" in strings
    assert "share it only" in strings["legalBody"] if lang == "en" else True
    assert "social media" in strings["legalBody"] if lang == "en" else True
    assert "public" in strings["legalBody"] if lang == "en" else True
    assert not re.search(r"\b112\b|\b116\s?123\b", " ".join(strings[key] for key in ("help", "supportBody", "supportLink", "emergencyBody")))
    assert "116 123" not in strings["supportBody"]
    assert all(phrase in strings["supportBody"] for phrase in support_phrases[lang])
    assert all(phrase in strings["legalBody"] for phrase in privacy_phrases[lang])
    assert all("v0.2" not in note for note in strings["notesHistory"])
    assert "v16" not in strings["statusNote"]
    assert "Nesteidzies" not in strings["intro"]
    assert "Take your time" not in strings["intro"]
    assert "Не спешите" not in strings["intro"]
    assert "700" in strings["statusNote"] and "10" in strings["statusNote"]
    assert not any(value in strings["statusNote"] for value in ("712", "718", "48"))
    if lang == "lv":
        assert "tikai ar cilvēkiem, kuriem uzticaties" in strings["legalBody"]
        assert "sociālajos tīklos" in strings["legalBody"]
    if lang == "ru":
        assert "только с людьми, которым Вы доверяете" in strings["legalBody"]
        assert "социальных сетях" in strings["legalBody"]
assert ui["lv"]["intro"].startswith("Sagatavojieties")
informal_address = re.compile(r"\b(?:tu|tev|tevi|tevis|tavs|tava|tavam|tavai|vari|vēlies|izvēlies|uzticies)\b", re.IGNORECASE)
for key, text in ui["lv"].items():
    for value in text if isinstance(text, list) else [text]:
        assert not informal_address.search(value), key
assert ui["ru"]["intro"].startswith("Подготовьтесь") and "Вы" in ui["ru"]["guideBody"]
assert "isn’t a diagnosis" in ui["en"]["intro"] and "Skip any question" in ui["en"]["intro"]
for strings in ui.values():
    assert len(strings["intro"]) <= 170
    assert len(strings["privacy"]) <= 145
    assert len(strings["guideBody"].splitlines()) == 5
    assert len(strings["guideBody"]) <= 420
    assert len(strings["legalBody"]) <= 550
    assert len(strings["supportBody"]) <= 210
    assert len(strings["backupWarning"]) <= 115

print("PASS: all active locale catalogs align; review, privacy, support number, and current-change labels are present.")
