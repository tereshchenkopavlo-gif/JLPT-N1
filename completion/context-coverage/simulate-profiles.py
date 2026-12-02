"""Offline evaluation of confirmed links and exact-match fallback evidence.

Usage: simulate-profiles.py eligible-index.json candidate-fallback.json
The index must already exclude deferred cards and include validated links.
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

index, fallback = [json.loads(Path(p).read_text()) for p in sys.argv[1:]]
assert index['sourceSha256'] == fallback['sourceSha256']
cards = sorted(index['byCard'])
texts = {key: set(row['confirmed']) for key, row in index['byText'].items()}
assert all(ids <= set(cards) for ids in texts.values())


def order(seed, ids):
    return sorted(ids, key=lambda key: hashlib.sha256(f'{seed}/{key}'.encode()).digest())


def simulate(name, mastery, history_size):
    totals, gap_ids, density = Counter(), Counter(), Counter()
    for i in range(120):
        seed = f'profiles-v1/{i}'
        known = set(order(seed + '/known', cards)[:int(mastery * len(cards))])
        history = set(order(seed + '/history', texts)[:history_size])
        available = {key: ids for key, ids in texts.items() if key not in history}
        # Six vocabulary and two grammar priorities, including due reviews.
        vocab, grammar = (order(seed + '/priority', [c for c in cards if c.startswith(kind)])
                          for kind in ('v:', 'g:'))
        def prioritize(ranked, due_count, new_count):
            return [c for c in ranked if c in known][:due_count] + [
                c for c in ranked if c not in known][:new_count]
        required = prioritize(vocab, 4, 2) + prioritize(grammar, 1, 1)
        assert len(required) == len(set(required)) == 8
        options = [c for c in vocab if c not in required and c not in known][:24]
        fixed = required + options[:2]
        totals['fixed_text'] += max(len(set(fixed) & ids) for ids in available.values())

        def session(ids):
            return required + sorted(options, key=lambda c: c not in ids)[:2]

        best = min(available, key=lambda key: (-len(set(session(available[key])) & available[key]), key))
        chosen = session(available[best])
        assert len(chosen) == len(set(chosen)) == 10 and set(required) <= set(chosen)
        for card in chosen:
            if card in available[best]:
                totals['adapted_text'] += 1
                continue
            medium = next((m for m in ('exercise', 'example', 'micro') if card in fallback[m]), 'gap')
            totals[medium] += 1
            if medium == 'gap':
                gap_ids[card] += 1
        for ids in available.values():
            pending = ids - known
            density[f"v{sum(c.startswith('v:') for c in pending)}/g{sum(c.startswith('g:') for c in pending)}"] += 1

    assert sum(totals[k] for k in ('adapted_text', 'exercise', 'example', 'micro', 'gap')) == 1200
    assert sum(density.values()) == 120 * (len(texts) - history_size)
    return dict(profile=name, mastery=mastery, excluded_prior_texts=history_size,
                study=dict(totals), gaps=dict(sorted(gap_ids.items())), prereading=dict(sorted(density.items())))


print(json.dumps({'sourceSha256': index['sourceSha256'], 'results': [
    simulate('early', .15, 0), simulate('intermediate', .5, 40), simulate('advanced', .85, 120),
]}, indent=2))
