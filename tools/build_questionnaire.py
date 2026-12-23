#!/usr/bin/env python3
"""Build the complete offline questionnaire from separate app and question sources.

Usage: python tools/build_questionnaire.py
       python tools/build_questionnaire.py --output /tmp/questionnaire.html
"""
import argparse
import hashlib
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "src" / "app"
QUESTIONNAIRE = ROOT / "src" / "questionnaire"
SOURCE_LANGS = ("lv", "en", "ru")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_app_sources(guided=False):
    """Assemble the app's explicit ordered source list without reading question data."""
    manifest = read_json(APP / "build.json")
    if manifest.get("schema") != "questionnaire-app-build-v1":
        raise ValueError("Invalid application build manifest")

    def read_sources(key):
        paths = manifest.get(key)
        if not isinstance(paths, list) or not paths or len(paths) != len(set(paths)):
            raise ValueError("Application manifest must list unique " + key)
        if guided:
            # Guided owns its startup and storage. No Full app, recovery or alternate start path.
            if key == "styles":
                return ""
            paths = ["reports/review-priority.js", "reports/reports.js", "screens/question.js"]
        sources = []
        for relative_path in paths:
            if not isinstance(relative_path, str) or not relative_path.strip():
                raise ValueError("Invalid application source path in " + key)
            path = (APP / relative_path).resolve()
            if not path.is_relative_to(APP.resolve()) or not path.is_file():
                raise ValueError("Application source is missing or outside src/app: " + relative_path)
            source = path.read_text(encoding="utf-8")
            if guided and relative_path == "screens/question.js":
                # Expose the existing display-only helpers without changing the default Full build.
                hook = "screens.question = function"
                if source.count(hook) != 1:
                    raise ValueError("Shared question guidance export is unavailable")
                guidance = ('screens.guidance = (q,t,ui)=>{const f=frequencyAids(q,t,ui),'
                            'i=impactAids(q,t,ui);return {labels:(f??i)?.labels,exact:!!f,'
                            'month:(f?.family==="28"||!!i)&&month28Windows.has(normalized(t.time))};};\n')
                source = source.replace(hook, guidance + hook)
            sources.append(source)
        return "".join(sources)

    return read_sources("styles"), read_sources("scripts")


def load_module_titles():
    """Load exact frozen section headings for the full-bank module selector."""
    result = {}
    expected = [f"{number:02d}" for number in range(1, 49)]
    for lang in SOURCE_LANGS:
        catalog = read_json(QUESTIONNAIRE / "i18n" / ("module-titles." + lang + ".json"))
        titles = catalog.get("titles")
        if (catalog.get("schema") != "frozen-module-titles-v1" or catalog.get("lang") != lang
                or not isinstance(titles, dict) or list(titles) != expected
                or not all(isinstance(title, str) and title.strip() for title in titles.values())):
            raise ValueError("Invalid full-bank module titles: " + lang)
        result[lang] = titles
    return result


def adapt_source_entry(entry):
    """Map one frozen LV/EN/RU module entry to the shared engine's question shape."""
    lv = entry["lv"]
    section = lv["section"]
    q = {
        "id": lv["id"],
        "order": entry["order"],
        "module": str(section).zfill(2),
        "sourceModule": str(section).zfill(2),
        "originModule": section,
        "section": section,
        "profile": lv["profile"],
        "multi": lv["multi"],
        "context": lv["context"],
        "choiceCodes": list(lv["choices"]),
        "exclusive": lv["exclusive"],
        "incompatible": lv["incompatible"],
        "answerStatus": lv["answerStatus"],
        "type": lv.get("type", "choice"),
        "translations": {},
    }
    if "maxChoices" in lv:
        q["maxChoices"] = lv["maxChoices"]
    if "help" in lv:
        q["help"] = lv["help"]
    for lang in SOURCE_LANGS:
        source = lv if lang == "lv" else entry[lang]
        translation = {
            "title": source["title"],
            "time": source["time"],
            "choices": source["choices"],
        }
        if "help" in source:
            translation["help"] = source["help"]
        q["translations"][lang] = translation
    return q


def build_source_groups():
    """Build optional engine groups directly from the immutable 48-module bank."""
    titles = load_module_titles()
    files = sorted((ROOT / "src" / "modules").glob("182_MODULE_*_LV_EN_RU_v16.json"))
    if len(files) != 48:
        raise ValueError(f"Expected 48 original module files; found {len(files)}")
    groups = {}
    ids, orders = set(), set()
    for expected_section, path in enumerate(files, 1):
        module = read_json(path)
        section = module.get("section")
        if (module.get("schema") != "question-module-bundle-v1" or section != expected_section
                or module.get("count") != len(module.get("entries", []))):
            raise ValueError("Invalid source module: " + path.name)
        for lang in SOURCE_LANGS:
            if module["published_status"].get(lang) not in ("v16", "draft-not-reviewed"):
                raise ValueError("Unknown source language status: " + lang)
        for entry in module["entries"]:
            q = adapt_source_entry(entry)
            if q["id"] in ids or q["order"] in orders:
                raise ValueError("Duplicate full-bank ID/order: " + q["id"])
            ids.add(q["id"]);orders.add(q["order"])
            key = q["module"]
            if key not in groups:
                group_titles = {lang: titles[lang][key] for lang in SOURCE_LANGS}
                groups[key] = {"id": key, "titles": group_titles, "concerns": group_titles,
                               "required": False, "questions": []}
            groups[key]["questions"].append(q)
    by_id = {q["id"]: q for group in groups.values() for q in group["questions"]}
    for group in groups.values():
        for q in group["questions"]:
            context = q.get("context")
            if context and (context["id"] not in by_id or by_id[context["id"]]["order"] >= q["order"]):
                raise ValueError("Invalid source condition: " + q["id"])
    expected_groups = {f"{number:02d}" for number in range(1, 49)}
    if set(groups) != expected_groups or len(ids) != 712:
        raise ValueError(f"Full-bank count/group mismatch: {len(groups)} groups, {len(ids)} questions")
    return [groups[key] for key in sorted(groups)]


def contains_weight_key(value):
    if isinstance(value, dict):
        return any("weight" in key.lower() or contains_weight_key(item)
                   for key, item in value.items())
    if isinstance(value, list):
        return any(contains_weight_key(item) for item in value)
    return False


def check_catalog(reference, translation, field):
    if type(reference) is not type(translation):
        raise ValueError(f"{field}: translation type differs")
    if isinstance(reference, dict):
        if reference.keys() != translation.keys():
            raise ValueError(f"{field}: translation keys differ")
        for key in reference:
            check_catalog(reference[key], translation[key], f"{field}.{key}")
    elif isinstance(reference, list):
        if len(reference) != len(translation):
            raise ValueError(f"{field}: translation list length differs")
        for index, (source, translated) in enumerate(zip(reference, translation)):
            check_catalog(source, translated, f"{field}[{index}]")
    elif isinstance(reference, str):
        placeholders = r"\{[A-Za-z_][A-Za-z_0-9]*\}"
        if (bool(reference.strip()) != bool(translation.strip())
                or Counter(re.findall(placeholders, reference)) != Counter(re.findall(placeholders, translation))):
            raise ValueError(f"{field}: translation text or placeholders differ")


def apply_translation_packs(bundle, packs):
    """Add validated wording only. The source bank still owns question behavior."""
    # The script is also launched directly from tools/, where the repo is not on sys.path.
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from translations import workspace

    reference_ui = bundle["ui"]["lv"]
    question_rules = bundle["presentation"]["questions"]
    reference_sections = {group["id"]: group["titles"]["lv"] for group in bundle["groups"]}
    reference_reports = {qid: rule["labels"]["lv"] for qid, rule in question_rules.items() if "labels" in rule}
    for locale in packs:
        folder = ROOT / "translations" / locale

        def catalog(filename, key, reference, schema=None):
            document = workspace.read_json(folder / filename)
            if (not isinstance(document, dict) or document.get("lang") != locale
                    or (schema and document.get("schema") != schema)):
                raise ValueError(f"{locale}/{filename}: invalid catalog header")
            translated = document.get(key)
            check_catalog(reference, translated, f"{locale}/{filename}")
            return translated

        ui = catalog("ui.json", "strings", {k: v for k, v in reference_ui.items() if k != "medicine"},
                     "questionnaire-ui-locale-v1")
        ui["medicine"] = catalog("medicine.json", "strings", reference_ui["medicine"], "medicine-list-ui-v1")
        sections = catalog("section-titles.json", "titles", reference_sections)
        labels = catalog("report-labels.json", "labels", reference_reports)
        question_files = {path.stem for path in (folder / "questions").glob("*.json")}
        unexpected = question_files - set(workspace.MODULES)
        if unexpected:
            raise ValueError(f"{locale}: unknown translation module files: {', '.join(sorted(unexpected))}")
        by_id = {}
        for module in workspace.MODULES:
            path = folder / "questions" / f"{module}.json"
            try:
                pack = workspace.read_json(path)
                workspace.check_pack(workspace.load_source(module), pack, complete=True)
            except (OSError, ValueError) as error:
                raise ValueError(f"{locale}/questions/{module}.json: {error}") from error
            by_id.update(pack["questions"])

        bundle["ui"][locale] = ui
        for group in bundle["groups"]:
            # Concerns and titles share the same dictionary in the full-bank bundle.
            group["titles"][locale] = sections[group["id"]]
            for question in group["questions"]:
                question["translations"][locale] = by_id[question["id"]]
        for qid, label in labels.items():
            question_rules[qid]["labels"][locale] = label
        bundle["release_status"][locale] = "DRAFT_NOT_RELEASED"
    bundle["languageNames"] = packs


def build_bundle(config_path=None):
    """Assemble the complete 48-section bank without copying question sources."""
    config = read_json(config_path or QUESTIONNAIRE / "build.json")
    if config.get("schema") != "questionnaire-build-v1":
        raise ValueError("Invalid questionnaire build configuration")
    packs = config.get("translationPacks", {})
    if not isinstance(packs, dict) or any(
        locale in SOURCE_LANGS or not re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*", locale)
        or not isinstance(name, str) or not name.strip()
        for locale, name in packs.items()
    ):
        raise ValueError("Invalid translationPacks language registry")
    ui = {}
    for lang in SOURCE_LANGS:
        catalog = read_json(APP / "i18n" / ("ui." + lang + ".json"))
        if catalog.get("lang") != lang:
            raise ValueError("Wrong interface locale: " + lang)
        ui[lang] = catalog["strings"]
        medicine = read_json(APP / "i18n" / ("medicine." + lang + ".json"))
        if medicine.get("schema") != "medicine-list-ui-v1" or medicine.get("lang") != lang:
            raise ValueError("Wrong medicine-list locale: " + lang)
        ui[lang]["medicine"] = medicine["strings"]

    source_groups = build_source_groups()
    by_id = {q["id"]: q for group in source_groups for q in group["questions"]}
    layout = read_json(QUESTIONNAIRE / "layout.json")
    presentation = read_json(QUESTIONNAIRE / "presentation.json")
    if (layout.get("schema") != "questionnaire-layout-v1"
            or presentation.get("schema") != "questionnaire-presentation-v1"):
        raise ValueError("Invalid questionnaire presentation configuration")
    if contains_weight_key(presentation):
        raise ValueError("Weight metadata is no longer supported")
    contact = presentation.get("feedbackContactEmail", "")
    if not isinstance(contact, str) or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", contact):
        raise ValueError("A valid project-feedback contact email is required")
    for qid, rule in presentation["questions"].items():
        if qid not in by_id:
            raise ValueError("Presentation references an unknown question: " + qid)
        q = by_id[qid]
        if "allowAllChoices" in rule and (rule["allowAllChoices"] is not True or not q.get("maxChoices")):
            raise ValueError("Expected a capped question for allowAllChoices: " + qid)
        if "labels" in rule and set(rule["labels"]) != set(SOURCE_LANGS):
            raise ValueError("Missing report label language: " + qid)
        if any(code not in q["choiceCodes"] or level not in ("support", "emergency")
               for code, level in rule.get("support", {}).items()):
            raise ValueError("Invalid support trigger: " + qid)
    for qid, codes in presentation.get("boldAnswers", {}).items():
        if qid not in by_id or not isinstance(codes, list) or not codes:
            raise ValueError("Invalid bold-answer question: " + qid)
        if len(set(codes)) != len(codes) or any(code not in by_id[qid]["choiceCodes"] for code in codes):
            raise ValueError("Invalid bold-answer code: " + qid)

    module_ids = {f"{number:02d}" for number in range(1, 49)}
    full_order = layout.get("full_order", [])
    section_groups = layout.get("section_groups", [])
    section_ids = [group.get("id") for group in section_groups if isinstance(group, dict)]
    topic_order = presentation.get("topicOrder", [])
    if (len(full_order) != 48 or len(set(full_order)) != 48 or set(full_order) != module_ids
            or len(section_groups) == 0 or len(section_ids) != len(section_groups)
            or len(set(section_ids)) != len(section_ids)
            or len(topic_order) != len(section_ids) or len(set(topic_order)) != len(topic_order)
            or set(topic_order) != set(section_ids)):
        raise ValueError("Source-module order and user-section/report order must be complete and unique")
    source_to_section = {}
    for section_group in section_groups:
        if set(section_group.get("title", {})) != set(SOURCE_LANGS):
            raise ValueError("Each user-facing section requires a title in all languages")
        modules = section_group.get("source_modules")
        if not isinstance(modules, list) or not modules:
            raise ValueError("Each user-facing section must list its source modules")
        for module_id in modules:
            if module_id not in module_ids or module_id in source_to_section:
                raise ValueError("User-facing section mapping has an unknown or duplicate source module")
            source_to_section[module_id] = section_group["id"]
    if set(source_to_section) != module_ids:
        raise ValueError("Every original source module must belong to exactly one user-facing section")
    source_by_group = {group["id"]: group for group in source_groups}
    ordered_groups = []
    for section_group in section_groups:
        section_id = section_group["id"]
        questions = []
        for module_id in full_order:
            if source_to_section[module_id] != section_id:
                continue
            for source_question in source_by_group[module_id]["questions"]:
                question = dict(source_question)
                question["sourceModule"] = module_id
                question["module"] = section_id
                if presentation["questions"].get(question["id"], {}).get("allowAllChoices"):
                    del question["maxChoices"]
                questions.append(question)
        if len(questions) < 30:
            raise ValueError("Each user-facing section must contain at least 30 source questions: " + section_id)
        ordered_groups.append({
            "id": section_id,
            "titles": section_group["title"],
            "concerns": section_group["title"],
            "required": False,
            "questionCount": len(questions),
            "sourceModules": section_group["source_modules"],
            "questions": questions,
        })
    groups = ordered_groups
    by_id = {q["id"]: q for group in groups for q in group["questions"]}
    positions = {q["id"]: index for index, q in enumerate(
        question for group in groups for question in group["questions"])}
    for qid, q in by_id.items():
        if q.get("context") and positions[q["context"]["id"]] >= positions[qid]:
            raise ValueError("Navigation must keep condition parent before follow-up: " + qid)

    bundle = {
        "schema": "offline-questionnaire-full-bank-v1",
        "version": config["version"],
        "layout_version": layout["version"],
        "source_module_to_section": source_to_section,
        "previous_layout_versions": ["optional-topics-v1-full-bank"],
        "legacy_opening_groups": [],
        "baseline": config["baseline"],
        "ui": ui,
        "groups": groups,
        "presentation": presentation,
        "release_status": {"lv": "PROTOTYPE", "en": "DRAFT_NOT_RELEASED", "ru": "DRAFT_NOT_RELEASED"},
    }
    if packs:
        apply_translation_packs(bundle, packs)
    apply_local_emergency_notices(bundle)
    apply_panic_peak_clarification(bundle)
    apply_appointment_guidance(bundle)
    apply_m46_additions(bundle)
    priority = read_json(QUESTIONNAIRE / "report-priority.json")
    apply_m06_responsibility_context(bundle, priority)
    apply_m06_action_history(bundle, priority)
    validate_report_priority(priority, [q for group in bundle["groups"] for q in group["questions"]])
    bundle["presentation"]["reportPriority"] = priority
    if config.get("guidedReview"):
        if config_path is None or config_path.name != "v0.2.30-guided.json":
            raise ValueError("Guided is an explicit review candidate, not a distribution build")
        guided = read_json(APP / "guided" / "routing.json")
        question_ids = {q["id"] for group in groups for q in group["questions"]}
        policy = guided["policy"]
        ids = set(guided["overrides"]) | set(guided["answerMeanings"]) | set(policy["core"]) | set(policy["topicSignals"]) | set(policy["earlySafety"]) | set(policy["support"])
        if not ids <= question_ids:
            raise ValueError("Guided metadata references an unknown question")
        for locale, ui in bundle["ui"].items():
            for key, patch in guided["medicineCopy"].get(locale, {}).items():
                if isinstance(patch, dict):
                    ui["medicine"][key].update(patch)
                else:
                    ui["medicine"][key] = patch
            for key in ("notesHistory", "notesBriefHistory"):
                ui[key] = ["22.12.2026 — " + guided["update"][locale], *ui[key][:9]]
        bundle["guided"] = guided
    return bundle


def apply_m46_additions(bundle):
    """Add explicitly separate questions; never alter the immutable v16 source bank."""
    data = read_json(QUESTIONNAIRE / "m46-additions.json")
    expected = {"M46_07", "M46_08", "M46_09"}
    items = data.get("questions", [])
    if (data.get("schema") != "questionnaire-m46-additions-v1"
            or data.get("insertAfter") != "M46_03" or len(items) != 3
            or {q.get("id") for q in items} != expected):
        raise ValueError("Invalid M46 additions")
    existing = [q for group in bundle["groups"] for q in group["questions"]]
    ids, orders = {q["id"] for q in existing}, {q["order"] for q in existing}
    locales = set(SOURCE_LANGS) | set(read_json(QUESTIONNAIRE / "build.json").get("translationPacks", {})) | set(bundle["ui"])
    section = bundle["source_module_to_section"]["46"]
    for q in items:
        codes = q.get("choiceCodes")
        if (q["id"] in ids or type(q.get("order")) is not int or q["order"] in orders
                or q.get("sourceModule") != "46" or q.get("originModule") != 46
                or q.get("context") is not None or q.get("type") != "choice" or q.get("multi") is not False
                or not isinstance(codes, list) or len(codes) < 3 or len(codes) != len(set(codes))
                or set(q.get("answerStatus", {})) != set(codes)
                or set(q.get("translations", {})) != locales):
            raise ValueError("Invalid supplemental M46 contract: " + q["id"])
        for locale, text in q["translations"].items():
            if (not all(isinstance(text.get(key), str) and text[key].strip() for key in ("title", "time", "help"))
                    or set(text.get("choices", {})) != set(codes)
                    or not all(isinstance(value, str) and value.strip() for value in text["choices"].values())):
                raise ValueError("Incomplete M46 wording: " + q["id"] + "/" + locale)
        q["translations"] = {locale: text for locale, text in q["translations"].items() if locale in bundle["ui"]}
        q["module"] = section
        ids.add(q["id"]); orders.add(q["order"])
    group = next(group for group in bundle["groups"] if group["id"] == section)
    position = next(i for i, q in enumerate(group["questions"]) if q["id"] == data["insertAfter"]) + 1
    group["questions"][position:position] = items
    group["questionCount"] = len(group["questions"])


def apply_m06_responsibility_context(bundle, priority):
    """Insert one independently removable M06 item and its editorial metadata."""
    data = read_json(QUESTIONNAIRE / "m06-responsibility-context.json")
    question = data.get("question", {})
    rule = data.get("reportPriority")
    locales = set(SOURCE_LANGS) | set(read_json(QUESTIONNAIRE / "build.json").get("translationPacks", {})) | set(bundle["ui"])
    existing = [q for group in bundle["groups"] for q in group["questions"]]
    expected_status = dict(A="answered", B="answered", C="answered", D="answered", E="uncertain", F="refused")
    expected_priority = {"default": 3, "answers": dict(A=4, B=3, C=3, D=3, E=3, F=3)}
    if (data.get("schema") != "questionnaire-m06-responsibility-context-v1"
            or data.get("insertAfter") != "M06_24" or data.get("relatedGroup") != "current_safety"
            or question.get("id") != "M06_25" or question.get("sourceModule") != "06"
            or question.get("originModule") != 6 or question.get("section") != 6
            or type(question.get("order")) is not int
            or question["order"] in {q["order"] for q in existing}
            or question["id"] in {q["id"] for q in existing}
            or question.get("context") is not None or question.get("multi") is not False
            or question.get("type") != "choice" or question.get("choiceCodes") != list("ABCDEF")
            or question.get("answerStatus") != expected_status or rule != expected_priority
            or set(question.get("translations", {})) != locales
            or question["id"] in priority["questions"]
            or data["relatedGroup"] not in priority["relatedGroups"]):
        raise ValueError("Invalid M06 responsibility-context contract")
    for locale, text in question["translations"].items():
        if (not all(isinstance(text.get(key), str) and text[key].strip() for key in ("title", "time", "help"))
                or list(text.get("choices", {})) != list("ABCDEF")
                or not all(isinstance(value, str) and value.strip() for value in text["choices"].values())):
            raise ValueError("Incomplete M06 responsibility-context wording: " + locale)
    section = bundle["source_module_to_section"]["06"]
    group = next(group for group in bundle["groups"] if group["id"] == section)
    position = next(i for i, q in enumerate(group["questions"]) if q["id"] == data["insertAfter"]) + 1
    question["module"] = section
    question["translations"] = {locale: text for locale, text in question["translations"].items() if locale in bundle["ui"]}
    group["questions"].insert(position, question)
    group["questionCount"] = len(group["questions"])
    priority["questions"][question["id"]] = rule
    priority["relatedGroups"][data["relatedGroup"]].append(question["id"])


def apply_m06_action_history(bundle, priority):
    """Insert independently scoped action/intent history and same-occasion timing."""
    data = read_json(QUESTIONNAIRE / "m06-action-history.json")
    items, rules = data.get("questions", []), data.get("reportPriorities", {})
    expected = {"M06_26": {"default": 3, "answers": dict(A=3, B=3, C=3, D=3, E=1, F=3, G=3)},
                "M06_27": {"default": 3, "answers": dict(A=4, B=4, C=3, D=3, E=3, F=1, G=3, H=3)}}
    if (data.get("schema") != "questionnaire-m06-action-history-v1"
            or data.get("insertAfter") != "M06_09" or len(items) != 2
            or [q.get("id") for q in items] != list(expected) or rules != expected):
        raise ValueError("Invalid M06 action-history catalog")
    existing = [q for group in bundle["groups"] for q in group["questions"]]
    by_id = {q["id"]: q for q in existing}
    ids, orders = set(by_id), {q["order"] for q in existing}
    locales = set(SOURCE_LANGS) | set(read_json(QUESTIONNAIRE / "build.json").get("translationPacks", {})) | set(bundle["ui"])
    for index, q in enumerate(items):
        codes = list("ABCDEFG" if index == 0 else "ABCDEFGH")
        context = None if index == 0 else {"id": "M06_26", "showValues": list("ABCD")}
        statuses = {code: "uncertain" if code == codes[-2] else "refused" if code == codes[-1] else "answered" for code in codes}
        if (q["id"] in ids or q["id"] in priority["questions"]
                or type(q.get("order")) is not int or q["order"] in orders
                or q.get("sourceModule") != "06" or q.get("originModule") != 6 or q.get("section") != 6
                or q.get("type") != "choice" or q.get("multi") is not False
                or q.get("context") != context or q.get("choiceCodes") != codes
                or q.get("answerStatus") != statuses or q.get("exclusive") != "" or q.get("incompatible") != []
                or set(q.get("translations", {})) != locales):
            raise ValueError("Invalid M06 action-history question: " + q["id"])
        for locale, t in q["translations"].items():
            if (not all(isinstance(t.get(key), str) and t[key].strip() for key in ("title", "time"))
                    or list(t.get("choices", {})) != codes
                    or not all(isinstance(v, str) and v.strip() for v in t["choices"].values())
                    or (index == 0 and (not isinstance(t.get("help"), str) or not t["help"].strip()
                        or not isinstance(t.get("scope"), str) or not t["scope"].strip() or t["scope"] not in t["time"]))):
                raise ValueError("Incomplete M06 action-history wording: " + q["id"] + "/" + locale)
            # Active recency labels remain authoritative; all configured wording is structurally validated.
            if index == 1 and locale in bundle["ui"] and t["choices"] != by_id["M06_09"]["translations"][locale]["choices"]:
                raise ValueError("M06 action-history timing must retain existing recency meanings")
        ids.add(q["id"]); orders.add(q["order"])
    section = bundle["source_module_to_section"]["06"]
    group = next(g for g in bundle["groups"] if g["id"] == section)
    position = next(i for i, q in enumerate(group["questions"]) if q["id"] == data["insertAfter"]) + 1
    for q in items:
        q["module"] = section
        q["translations"] = {lang: t for lang, t in q["translations"].items() if lang in bundle["ui"]}
        priority["questions"][q["id"]] = rules[q["id"]]
    group["questions"][position:position] = items
    group["questionCount"] = len(group["questions"])


def validate_report_priority(policy, questions):
    """Validate report-only editorial metadata without changing clinical/source records."""
    by_id = {q["id"]: q for q in questions}
    if (policy.get("schema") != "report-review-priority-v1"
            or policy.get("status") != "EDITORIAL_DRAFT_NOT_CLINICALLY_VALIDATED"
            or contains_weight_key(policy)
            or set(policy.get("questions", {})) != set(by_id)):
        raise ValueError("Report priority must cover every question exactly")
    def valid(value):
        return type(value) is int and 1 <= value <= 5
    for qid, rule in policy["questions"].items():
        if (not valid(rule.get("default"))
                or set(rule.get("answers", {})) != set(by_id[qid]["choiceCodes"])
                or not all(valid(value) for value in rule["answers"].values())):
            raise ValueError("Invalid report-priority ID/code rule: " + qid)
        if any(rule["answers"][code] != 3 for code, status in by_id[qid].get("answerStatus", {}).items()
               if status in ("uncertain", "refused")):
            raise ValueError("Uncertain/refused responses must keep neutral review priority: " + qid)
    seen = set()
    for group, ids in policy.get("relatedGroups", {}).items():
        if (not isinstance(group, str) or not group or not isinstance(ids, list)
                or len(ids) < 2 or len(ids) != len(set(ids))
                or any(qid not in by_id or qid in seen for qid in ids)):
            raise ValueError("Invalid/overlapping report context group")
        seen.update(ids)


def apply_local_emergency_notices(bundle):
    """Localize only three emergency-service notices; frozen clinical items stay intact."""
    notices = read_json(QUESTIONNAIRE / "local-emergency-notices.json")
    expected = {"M15_19", "M18_13", "M30_17"}
    if notices.get("schema") != "local-emergency-notices-v1" or set(notices.get("questions", {})) != expected:
        raise ValueError("Invalid local emergency notices")
    by_id = {q["id"]: q for group in bundle["groups"] for q in group["questions"]}
    for qid, localized in notices["questions"].items():
        for locale in bundle["ui"]:
            text = localized.get(locale)
            if not isinstance(text, str) or not text.strip() or re.search(r"\b112\b|\b116\s?123\b", text):
                raise ValueError("Missing country-neutral emergency notice: " + qid + "/" + locale)
            by_id[qid]["translations"][locale]["time"] = text


def apply_panic_peak_clarification(bundle):
    """Explain peak timing for M04_01 without rewriting its frozen question or choices."""
    data = read_json(QUESTIONNAIRE / "panic-peak-clarification.json")
    if data.get("schema") != "panic-peak-clarification-v1":
        raise ValueError("Invalid panic peak clarification")
    question = next(q for group in bundle["groups"] for q in group["questions"] if q["id"] == "M04_01")
    for locale in bundle["ui"]:
        text = data.get("help", {}).get(locale)
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Missing panic peak clarification: " + locale)
        question["translations"][locale]["help"] = text


def apply_appointment_guidance(bundle):
    """Add two optional explanations without changing frozen questions or answer paths."""
    data = read_json(QUESTIONNAIRE / "appointment-guidance.json")
    questions = data.get("questions") if isinstance(data, dict) else None
    if (not isinstance(data, dict) or data.get("schema") != "questionnaire-appointment-guidance-v1"
            or not isinstance(questions, dict) or set(questions) != {"M14_02", "M02_09"}):
        raise ValueError("Invalid appointment guidance")
    by_id = {q["id"]: q for group in bundle["groups"] for q in group["questions"]}
    # A legacy build may deliberately disable a configured translation pack.
    # Validate the complete catalog, but apply only its active locales.
    configured = set(SOURCE_LANGS) | set(read_json(QUESTIONNAIRE / "build.json").get("translationPacks", {}))
    required_locales = configured | set(bundle["ui"])
    for qid, translations in questions.items():
        if (qid not in by_id or not isinstance(translations, dict)
                or set(translations) != required_locales):
            raise ValueError("Missing appointment guidance language or question: " + qid)
        for locale, text in translations.items():
            if not isinstance(text, str) or not text.strip():
                raise ValueError("Missing appointment guidance: " + qid + "/" + locale)
            if locale in bundle["ui"]:
                by_id[qid]["translations"][locale]["help"] = text


def build_visit_bundle():
    """Use only the short adult route and the observation route for public downloads."""
    data = build_bundle(QUESTIONNAIRE / "candidates" / "v0.2.30-guided.json")
    data["version"] = "0.2.34-visit-preparation"
    observer = read_json(APP / "observer" / "observer-data.json")
    strings = observer["strings"]
    if set(strings) != set(data["ui"]) or any(set(c) != set(strings["en"]) for c in strings.values()):
        raise ValueError("Incomplete observation translations")
    seen = set()
    for key, ages, group, level, gate in observer["bank"]:
        if key in seen or key not in strings["en"] or group not in strings["en"]:
            raise ValueError("Invalid observer question " + key)
        if gate != "-" and not set(gate.split(",")) <= seen:
            raise ValueError("Unreachable observer condition " + key)
        seen.add(key)
    for locale, ui in data["ui"].items():
        copy = strings[locale]
        ui["project"] = ui["shareTitle"] = copy["brand"]
        for field, updates in (("notesHistory", ("warningNote", "sendNote", "navNote", "themeNote", "baseNote")),
                               ("notesBriefHistory", ("warningBrief", "sendBrief", "navBrief", "themeBrief", "brief"))):
            latest = ("exportNote", "immediateNote") if field == "notesHistory" else ("exportBrief", "immediateBrief")
            ui[field] = (["23.12.2026 — " + copy[k] for k in latest] +
                         ["22.12.2026 — " + copy[k] for k in updates] + ui[field][:3])
    data["observer"] = observer
    return data


def build_visit_html():
    return make_html(build_visit_bundle())


def make_html(data=None):
    data = build_bundle() if data is None else data
    style, scripts = load_app_sources(guided="guided" in data)
    robots = ""
    if "guided" in data:
        guided = APP / "guided"
        style += (guided / "guided.css").read_text(encoding="utf-8")
        scripts += "\n;" + "\n;".join((guided / name).read_text(encoding="utf-8")
                                      for name in ("engine.js", "device.js", "report.js", "view.js"))
        robots = '<meta name="robots" content="noindex,nofollow">'
    opening = '<div id="app"></div>'
    status = "TEST ONLY — not clinically validated"
    if "observer" in data:
        if "guided" not in data:
            raise ValueError("The visit tool requires the short self-report")
        status = "Visit preparation only — no diagnosis"
        opening = '<div id="observe"></div><div id="app" hidden></div>'
        style += (APP / "observer" / "style.css").read_text(encoding="utf-8")
        scripts += "\n;" + (APP / "observer" / "safety.js").read_text(encoding="utf-8")
        scripts += "\n;" + (APP / "observer" / "observe.js").read_text(encoding="utf-8")
    data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # Never allow JSON values to prematurely terminate their script tag.
    data_json = data_json.replace("<", "\\u003c").replace(">", "\\u003e")
    return ('<!doctype html><html lang="lv"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<meta http-equiv="Content-Security-Policy" content="default-src &#39;none&#39;; '
            'script-src &#39;unsafe-inline&#39;; style-src &#39;unsafe-inline&#39;; '
            'img-src data:; connect-src &#39;none&#39;; form-action &#39;none&#39;; '
            'base-uri &#39;none&#39;; object-src &#39;none&#39;">'
            '<meta name="project-status" content="' + status + '">' + robots +
            '<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2032%2032%22%3E%3Cstyle%3E.bg%7Bfill%3A%23163f3e%7D.mark%7Bstroke%3A%23e9fffa%7D%40media%28prefers-color-scheme%3Adark%29%7B.bg%7Bfill%3A%23a8e1d4%7D.mark%7Bstroke%3A%23163f3e%7D%7D%3C%2Fstyle%3E%3Crect%20class%3D%22bg%22%20x%3D%221%22%20y%3D%221%22%20width%3D%2230%22%20height%3D%2230%22%20rx%3D%227%22%2F%3E%3Cpath%20class%3D%22mark%22%20d%3D%22M11%207h10l2%203v15H9V7m4-1h6v4h-6m0%205h6m-6%205h6%22%20fill%3D%22none%22%20stroke-width%3D%222.8%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%2F%3E%3C%2Fsvg%3E">'
            '<title>' + html.escape(data["ui"]["lv"]["project"]) + '</title>'
            '<style>' + style + '</style></head><body>' + opening +
            '<script id="questionnaire-data" type="application/json">' + data_json + '</script>'
            '<script>' + scripts + '</script>'
            '</body></html>\n')


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--output", type=Path, default=None)
    mode.add_argument("--translation-pack-test", action="store_true",
                      help="write a TEST file in this checkout's dedicated dist folder")
    mode.add_argument("--candidate", metavar="NAME",
                      help="build an explicit candidate from src/questionnaire/candidates")
    args = parser.parse_args()
    config_path = None
    if args.candidate:
        if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+-[a-z][a-z0-9-]*", args.candidate):
            parser.error("Invalid candidate name")
        config_path = QUESTIONNAIRE / "candidates" / (args.candidate + ".json")
        if config_path.resolve() != config_path or not config_path.is_file():
            parser.error("Unknown candidate: " + args.candidate)
    data = build_bundle(config_path=config_path)
    locale_suffix = "_".join(data["ui"]).upper()
    output_path = args.output or (ROOT / "dist" / f"QUESTIONNAIRE_{locale_suffix}_NOT_RELEASED.html")
    if args.translation_pack_test:
        output_path = ROOT / "dist" / "translation-pack-test" / "QUESTIONNAIRE_TRANSLATION_PACK_TEST.html"
    if args.candidate:
        output_path = (ROOT / "dist" / "candidates" / args.candidate
                       / f"QUESTIONNAIRE_{locale_suffix}_{args.candidate}.html")
    isolated = args.translation_pack_test or bool(args.candidate)
    if isolated and output_path.resolve() != output_path:
        parser.error("Isolated output must stay inside this checkout and cannot use redirected paths")
    output = make_html(data).encode("utf-8")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Isolated builds never overwrite an existing file or a link to another artifact.
    with output_path.open("xb" if isolated else "wb") as handle:
        handle.write(output)
    print("COMPLETE QUESTIONNAIRE BUILT:", output_path)
    print("SHA256:", hashlib.sha256(output).hexdigest())
    print("Languages:", ", ".join(data["ui"]))
    print("PROTOTYPE ONLY: browser, translation, and clinical approval NOT implied.")


if __name__ == "__main__":
    main()

