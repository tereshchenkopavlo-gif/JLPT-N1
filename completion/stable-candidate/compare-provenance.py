"""Compare the audited historical snapshot, published baseline, and stable candidate."""
import hashlib
import json
import re
import sys
from pathlib import Path

names = ("DEFAULT_VOCAB", "VOCAB_DETAILS_BY_ID", "GRAMMAR_DETAILS_BY_ID", "readingBank")
expected_sha256 = (
    "08e016a95f1786f243c29f54289edf5dd65aac4c43c9ff863b25c9f0422f75a3",
    "06a7d463257c83816b28532a261d0be42728386655722c8c58a2231b28f174c7",
    "4a5d45d3c6e989feda2eb59127ac7eb8b22e47d63e68ffa514e4597b8c13ac10",
)
paths = [Path(arg) for arg in sys.argv[1:]]
assert len(paths) == 3

def read(path, expected):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected, path
    html = raw.decode()
    return {name: json.JSONDecoder().raw_decode(
        html, re.search(r"const " + name + r"\s*=\s*", html).end()
    )[0] for name in names}

historical, published, candidate = [read(path, checksum) for path, checksum in zip(paths, expected_sha256)]
assert published == candidate

def indexed(value):
    return {str(row["id"]): row for row in value} if isinstance(value, list) else value

def compare(before, after):
    shared = before.keys() & after.keys()
    return {
        "historical_count": len(before),
        "current_count": len(after),
        "unchanged": sum(before[key] == after[key] for key in shared),
        "changed": sum(before[key] != after[key] for key in shared),
        "added": len(after.keys() - before.keys()),
        "removed": len(before.keys() - after.keys()),
    }

comparisons = {name: compare(indexed(historical[name]), indexed(published[name])) for name in names[:-1]}
for level in ("medium", "long"):
    # The historical bank includes legacy rows without IDs. Compare exact row payloads.
    encode = lambda row: json.dumps(row, sort_keys=True, ensure_ascii=False)
    before = historical["readingBank"][level]
    after = published["readingBank"][level]
    comparisons[level] = {
        "historical_count": len(before), "current_count": len(after),
        "historical_exact_payloads_still_present": len({encode(row) for row in before} & {encode(row) for row in after}),
    }
print(json.dumps({"sha256": expected_sha256, "published_equals_candidate_sections": True,
                  "historical_to_current": comparisons}, ensure_ascii=False, indent=2))
