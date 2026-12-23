"""Measure each text's prereading availability on a confirmed eligible index."""
import hashlib
import json
import sys
from pathlib import Path

index = json.loads(Path(sys.argv[1]).read_text())
cards = sorted(index['byCard'])
texts = index['byText']


def ranked(seed, keys):
    return sorted(keys, key=lambda key: hashlib.sha256(f'{seed}/{key}'.encode()).digest())


def measure(mastery, history_size):
    totals = {key: dict(level=row['level'], confirmed=len(row['confirmed']),
                        available=0, no_prereading=0) for key, row in texts.items()}
    for i in range(120):
        seed = f'profiles-v1/{i}'
        known = set(ranked(seed + '/known', cards)[:int(mastery * len(cards))])
        history = set(ranked(seed + '/history', texts)[:history_size])
        for key in texts.keys() - history:
            totals[key]['available'] += 1
            totals[key]['no_prereading'] += set(texts[key]['confirmed']) <= known
    available = sum(row['available'] for row in totals.values())
    missing = sum(row['no_prereading'] for row in totals.values())
    assert available == 120 * (len(texts) - history_size)
    return dict(mastery=mastery, prior_reads=history_size, available=available,
                with_prereading=available-missing, texts=totals)


results = [measure(mastery, history) for mastery in (.15, .85) for history in (0, 120)]
print(json.dumps(dict(sourceSha256=index['sourceSha256'], results=results), sort_keys=True, indent=2))
