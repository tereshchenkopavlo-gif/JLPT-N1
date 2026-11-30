"""Apply individually checked links and carry forward unchanged v153 pairs."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

current, old, decisions, source_index, notes = map(Path, sys.argv[1:])
def read(path, name):
    text = path.read_text()
    return json.JSONDecoder().raw_decode(text, re.search(rf"const {name}\s*=\s*", text).end())[0]

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert sha(old) == "35d68dd5c3ba2c02f0da6881fe33e356439ae53f664038799ac0a1aa74dc120d"
index = json.loads(source_index.read_text())
assert index["sourceSha256"] == sha(current)
texts = {}
for rows in read(current, "readingBank").values():
    for row in rows:
        key = row.get("id") or "legacy:" + hashlib.sha256(row["ja"].encode()).hexdigest()[:20]
        texts[key] = row["ja"]
new = []
for text_id, card, quote, rationale in json.loads(notes.read_text()):
    text = index["byText"][text_id]
    assert texts[text_id].count(quote) == 1
    assert card not in text["confirmed"]
    text["confirmed"][card] = dict(quote=quote, meaning=rationale, basis="editorial context check",
                                  confidence="high", textSha256=hashlib.sha256(texts[text_id].encode()).hexdigest())
    text["candidates"].pop(card, None)
    entry = index["byCard"][card]
    if text_id in entry["candidates"]:
        entry["candidates"].remove(text_id)
    entry["confirmed"].append(text_id)
    new.append(card)

for kind, report in index["summary"].items():
    cards = {k:v for k,v in index["byCard"].items() if k.startswith(kind+":")}
    report["confirmed"] = sum(bool(v["confirmed"]) for v in cards.values())
    report["confirmedByLength"] = {level: sum(any(index["byText"][t]["level"] == level for t in v["confirmed"])
                                              for v in cards.values()) for level in ("medium", "long")}
    report["oneConfirmedText"] = [k for k,v in cards.items() if len(v["confirmed"]) == 1]
    report["candidateOnly"] = [k for k,v in cards.items() if not v["confirmed"] and v["candidates"]]
    report["noObservedMatch"] = [k for k,v in cards.items() if not v["confirmed"] and not v["candidates"]]

before = read(old, "VOCAB_DETAILS_BY_ID")
after = read(current, "VOCAB_DETAILS_BY_ID")
pairs = {}
with decisions.open() as source:
    for row in csv.DictReader(source, delimiter="\t"):
        card = row["id"]
        if row["finalReview"] != "reviewed" or not 121 <= int(card) <= 320:
            continue
        if before[card] != after[card] or row["headword"] != before[card]["w"]:
            continue
        ja, uk = before[card]["examples"], before[card]["exampleTranslations"]
        matches = [{"index": i, "example": j, "translation": u} for i, (j,u) in enumerate(zip(ja, uk, strict=True)) if j and u]
        if matches:
            pairs["v:"+card] = matches
index["reusedExamples"] = {"basis": "v153 author audit", "sourceSha256": sha(old), "cards": pairs}
print(json.dumps(index, ensure_ascii=False))
