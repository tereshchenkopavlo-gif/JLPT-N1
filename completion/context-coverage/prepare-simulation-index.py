"""Prepare an offline simulation index from a scan and confirmed links.

Usage: prepare-simulation-index.py candidate.html scan.json links.json
"""
import hashlib
import json
import re
import sys
from pathlib import Path

html_path, scan_path, links_path = map(Path, sys.argv[1:])
raw = html_path.read_bytes()
html = raw.decode()
index = json.loads(scan_path.read_text())
assert index['sourceSha256'] == hashlib.sha256(raw).hexdigest()
bank_start = re.search(r'const readingBank\s*=\s*', html).end()
bank, _ = json.JSONDecoder().raw_decode(html, bank_start)
passages = {}
for rows in bank.values():
    for row in rows:
        text = row['ja']
        text_id = row.get('id') or 'legacy:' + hashlib.sha256(text.encode()).hexdigest()[:20]
        assert text_id not in passages, text_id
        passages[text_id] = text

by_text, by_card = index['byText'], index['byCard']
assert passages.keys() == by_text.keys()
seen = set()
for text_id, card_id, quote, rationale in json.loads(links_path.read_text()):
    key = (text_id, card_id)
    assert key not in seen and quote and passages[text_id].count(quote) == 1, key
    seen.add(key)
    passage, card = by_text[text_id], by_card[card_id]
    assert card_id not in passage['confirmed'] and text_id not in card['confirmed'], key
    passage['confirmed'][card_id] = {'quote': quote, 'meaning': rationale}
    passage['candidates'].pop(card_id, None)
    if text_id in card['candidates']:
        card['candidates'].remove(text_id)
    card['confirmed'].append(text_id)

deferred = re.search(r'const DEFERRED_SESSION_VOCAB\s*=\s*new Set\(\s*(\[[^;]*?\])\s*\)', html)
for card in json.loads(deferred[1]):
    card_id = f'v:{card}'
    by_card.pop(card_id)
    for passage in by_text.values():
        passage['confirmed'].pop(card_id, None)
        passage['candidates'].pop(card_id, None)

text_edges = {(text_id, card_id) for text_id, row in by_text.items() for card_id in row['confirmed']}
card_edges = {(text_id, card_id) for card_id, row in by_card.items() for text_id in row['confirmed']}
assert text_edges == card_edges
print(json.dumps({key: index[key] for key in ('sourceSha256', 'byText', 'byCard')}, ensure_ascii=False))
