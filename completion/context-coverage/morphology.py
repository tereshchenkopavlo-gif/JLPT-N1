"""Enrich the provisional index using local Janome dictionary analyses."""
import hashlib
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

from janome.tokenizer import Tokenizer

html = Path(sys.argv[1]).read_text()
index = json.loads(Path(sys.argv[2]).read_text())

def read(name):
    start = re.search(rf"const {name}\s*=\s*", html).end()
    return json.JSONDecoder().raw_decode(html, start)[0]

def normalize(text):
    text = unicodedata.normalize("NFKC", text)
    return "".join(chr(ord(c) - 96) if "ァ" <= c <= "ヶ" else c for c in text)

cards = defaultdict(set)
for card in read("DEFAULT_VOCAB"):
    key = f"v:{card['id']}"
    cards[normalize(card["w"])].add(key)
    if card.get("r"):
        cards[normalize(card["r"])].add(key)

tokenizer = Tokenizer()
added = defaultdict(int)
for rows in read("readingBank").values():
    for row in rows:
        text_id = row.get("id") or "legacy:" + hashlib.sha256(row["ja"].encode()).hexdigest()[:20]
        text = index["byText"][text_id]
        offset = 0
        for token in tokenizer.tokenize(row["ja"]):
            start = offset
            offset += len(token.surface)
            forms = [(token.base_form, "dictionary lemma"), (token.reading, "reading or spelling variant")]
            for form, basis in forms:
                if form == "*":
                    continue
                for key in sorted(cards.get(normalize(form), ())):
                    if key in text["confirmed"] or key in text["candidates"]:
                        continue
                    text["candidates"][key] = dict(quote=token.surface, index=start, basis=basis,
                                                   lemma=token.base_form, reading=token.reading,
                                                   pos=token.part_of_speech)
                    index["byCard"][key]["candidates"].append(text_id)
                    added[basis] += 1
entries = [(k,v) for k,v in index["byCard"].items() if k.startswith("v:")]
index["summary"]["v"]["candidateOnly"] = [k for k,v in entries if not v["confirmed"] and v["candidates"]]
index["summary"]["v"]["noObservedMatch"] = [k for k,v in entries if not v["confirmed"] and not v["candidates"]]
index["morphologyAddedEdges"] = dict(added)
print(json.dumps(index, ensure_ascii=False))
