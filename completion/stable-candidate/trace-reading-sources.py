import concurrent.futures
import hashlib
import json
import re
from pathlib import Path
from urllib.request import urlopen

REPO = "https://raw.githubusercontent.com/tereshchenkopavlo-gif/JLPT-N1/"
BASE = "99f42f7fbe6386e943b112e31dda5aa6b51a8600"

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def bank(filename, expected):
    raw = Path(filename).read_bytes()
    assert digest(raw) == expected
    return json.loads(re.search(r"const readingBank = (.+);", raw.decode())[1])

old = bank("old", "08e016a95f1786f243c29f54289edf5dd65aac4c43c9ff863b25c9f0422f75a3")
current = bank("current", "06a7d463257c83816b28532a261d0be42728386655722c8c58a2231b28f174c7")
tree = json.loads(Path("tree").read_text())
assert tree["sha"] == BASE and not tree["truncated"]
paths = [row["path"] for row in tree["tree"] if re.fullmatch(r"completion/c12[^/]*/drafts.json", row["path"])]

def source(path):
    with urlopen(REPO + BASE + "/" + path, timeout=25) as response:
        raw = response.read()
    return path, digest(raw), json.loads(raw)

with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    drafts = list(pool.map(source, paths))

entries = []
for level, texts in current.items():
    for row in texts:
        if row in old[level]:
            continue
        matches = []
        for path, checksum, data in drafts:
            for draft in data:
                if draft.get("id") != row["id"]:
                    continue
                matches.append({
                    "path": path, "file_sha256": checksum,
                    "japanese_exact": row["ja"] == draft.get("ja"),
                    "ukrainian_exact": row["uk"] == draft.get("uk"),
                    "questions_exact": row["questions"] == draft.get("questions"),
                })
        entries.append({"id": row["id"], "level": level, "title": row["title"], "sources": matches})
assert len(entries) == 40 and len({row["id"] for row in entries}) == 40
print(json.dumps({"source_commit": BASE, "source_files": len(paths), "entries": entries}, ensure_ascii=False, indent=2))
