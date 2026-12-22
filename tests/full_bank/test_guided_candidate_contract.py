"""The Guided review build is opt-in and shares the Full question bank."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from build_questionnaire import build_bundle, make_html

full = build_bundle()
candidate = build_bundle(ROOT / "src/questionnaire/candidates/v0.2.30-guided.json")
assert candidate["groups"] == full["groups"] and candidate["presentation"] == full["presentation"]
assert len({q["id"] for g in candidate["groups"] for q in g["questions"]}) == 718
assert "guided" not in full
html = make_html(candidate)
assert 'data-guided-open' not in html and 'data-guided-back' not in html
assert 'data-guided-language' in html and 'name="robots" content="noindex,nofollow"' in html
assert '<iframe' not in html and 'private-guided-embedded' not in html
assert 'data-guided-language' not in make_html(full)
assert 'paegle-questionnaire-progress-v1' not in html
embedded = json.loads(re.search(r'<script id="questionnaire-data" type="application/json">(.*?)</script>', html)[1])
assert embedded["guided"]["policy"]["protected"] == ["06", "18"]
print("PASS: named Guided candidate only, same official question bank, no embedded second document.")
