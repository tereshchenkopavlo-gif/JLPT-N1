"""Carry forward exact, author-accepted material from the release registry."""
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

root = Path(sys.argv[1])
current = Path(sys.argv[2])
archive = Path(sys.argv[3])
tree = json.loads((root / "tree").read_text())
blobs = {row["path"]: row["sha"] for row in tree["tree"] if row["type"] == "blob"}

def verified(path, name):
    raw = path.read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == blobs[name], name
    return raw

def extract(html, name):
    match = re.search(rf"const {name}\s*=\s*", html)
    if match:
        try:
            return json.JSONDecoder().raw_decode(html, match.end())[0]
        except ValueError:
            pass
    return {}

def content(raw):
    html = raw.decode()
    return {key: extract(html, name) for key, name in {
        "vocab": "VOCAB_DETAILS_BY_ID", "grammar": "GRAMMAR_DETAILS_BY_ID",
        "reviewed_meaning_quiz": "REVIEWED_MEANING_QUIZZES",
        "reviewed_reading_quiz": "REVIEWED_READING_OPTIONS", "reading": "readingBank",
    }.items()}

raw = verified(current, current.name)
target = content(raw)
registry = verified(root / "review-register.csv", "completion/review-register.csv")
accepted = {"example": {}, "exercise": {}, "micro": {}, "reading": {}}
pending = defaultdict(dict)
by_version = defaultdict(list)
for row in csv.DictReader(registry.decode().splitlines()):
    kind, key, evidence = (row[k] for k in ("kind", "key", "evidence"))
    if kind not in target or row["finalReview"] not in {"reviewed", "fixed_rechecked"}:
        continue
    match = re.match(r"(?:audit|completion/v)(\d+)", evidence)
    if not match:
        pending[kind][key] = "source version requires a specific mapping"
        continue
    by_version[match[1]].append(row)

def evidence_for(row, name):
    return {"snapshot": name, "registry": row["evidence"], "acceptance": "author"}

for version, rows in by_version.items():
    name = f"JLPT_N1_ukrainian_reading_v{version}.html"
    path = archive / name
    if not path.exists() or name not in blobs:
        for row in rows:
            pending[row["kind"]][row["key"]] = "snapshot unavailable"
        continue
    historical_raw = verified(path, name)
    before = content(historical_raw)
    for row in rows:
        kind, key = row["kind"], row["key"]
        declared = re.search(r"SHA-256\s*=\s*([0-9a-f]{64})", row["evidence"])
        if declared and hashlib.sha256(historical_raw).hexdigest() != declared[1]:
            pending[kind][key] = "declared digest did not match"
            continue
        if kind == "reading":
            def passage(bank):
                return next((t for items in bank.values() for t in items if t.get("id") == key), None)
            original, now = passage(before[kind]), passage(target[kind])
        else:
            lookup = key.removeprefix("r_") if kind == "reviewed_reading_quiz" else key
            original, now = before[kind].get(lookup), target[kind].get(lookup)
        evidence = evidence_for(row, name)
        if kind in ("vocab", "grammar"):
            if not original or not now or original.get("w") != now.get("w"):
                pending[kind][key] = "card shape or headword differs"
                continue
            old_pairs = list(zip(original.get("examples", ()), original.get("exampleTranslations", ())))
            current_pairs = zip(now.get("examples", ()), now.get("exampleTranslations", ()))
            matches = [{"index": i, **evidence} for i, pair in enumerate(current_pairs)
                       if all(pair) and pair in old_pairs]
            if matches:
                accepted["example"][kind[0] + ":" + key] = matches
            else:
                pending[kind][key] = "no identical example and translation pair"
        elif original is not None and original == now:
            if kind in ("reviewed_meaning_quiz", "reviewed_reading_quiz"):
                card = key.split("_", 1)[1]
                if before["vocab"].get(card) != target["vocab"].get(card):
                    pending[kind][key] = "dependent card fields differ"
                    continue
            category = "reading" if kind == "reading" else "exercise"
            accepted[category][key] = evidence
        else:
            pending[kind][key] = "reviewed payload differs or is unavailable"

# C12 drafts are reusable when the registered author acceptance names the
# batch and the whole published passage is byte-equivalent as structured data.
for row in csv.DictReader(registry.decode().splitlines()):
    key = row["key"]
    match = re.match(r"completion/(c12-batch\d+)/acceptance.md", row["evidence"])
    if row["kind"] != "reading" or row["finalReview"] != "reviewed" or not match:
        continue
    source = f"completion/{match[1]}/drafts.json"
    local = root / "drafts" / f"{match[1]}.json"
    if source not in blobs or not local.exists():
        continue
    draft = next((x for x in json.loads(verified(local, source)) if x.get("id") == key), None)
    published = next((x for rows in target["reading"].values() for x in rows if x.get("id") == key), None)
    if draft is not None and draft == published:
        accepted["reading"][key] = evidence_for(row, source)
        pending["reading"].pop(key, None)

print(json.dumps({"sourceSha256": hashlib.sha256(raw).hexdigest(),
                  "sourceCommit": tree["sha"], **accepted, "pending": pending}, ensure_ascii=False))
