"""Compose the accepted study-tab update with the stable candidate and translations."""
import ast
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

base, published, rename, output = map(Path, sys.argv[1:])
root = Path(__file__).resolve().parent
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert sha(published) == "1218cdd41645dfaa7d8e87f719ff3593f70744812bc1ce753183def7465415c3"
with tempfile.TemporaryDirectory() as directory:
    stable = Path(directory) / "stable.html"
    translated = Path(directory) / "translated.html"
    subprocess.run([sys.executable, root / "build-stable.py", base, stable], check=True)
    assert sha(stable) == "4a5d45d3c6e989feda2eb59127ac7eb8b22e47d63e68ffa514e4597b8c13ac10"
    review = subprocess.check_output([sys.executable, root.parent / "uk-cultural-review/edits.py", stable, translated])
    assert sha(translated) == "c9fce426226eb56142588d723d07ef8c8bf7431503b77439b1e1e2a990da83ca"
    text = translated.read_text()
    original = text
    module = ast.parse(rename.read_text())
    changes, = [ast.literal_eval(node.value) for node in module.body
                if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "changes" for t in node.targets)]
    source = base.read_text()
    for old, new in changes.items():
        assert old in source and new not in source
        source = source.replace(old, new)
        assert old in text and new not in text
        text = text.replace(old, new)
    assert source.encode() == published.read_bytes()
    rollback = text
    for old, new in reversed(list(changes.items())):
        rollback = rollback.replace(new, old)
    assert rollback == original
    for code in re.findall(r"<script(?:\s[^>]*)?>(.*?)</script>", text, re.S):
        subprocess.run(["node", "--check"], input=code, text=True, check=True)
    output.write_bytes(text.encode())
    print(json.dumps({"sha256": sha(output), "translation_sha256": sha(translated),
                      "translated_fields": len(json.loads(review)["fields"]),
                      "published_label_changes": len(changes)}, ensure_ascii=False))
