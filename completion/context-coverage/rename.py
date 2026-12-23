"""Build the label-only candidate from the pinned current release."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

source, target = map(Path, sys.argv[1:])
raw = source.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "06a7d463257c83816b28532a261d0be42728386655722c8c58a2231b28f174c7"
html = raw.decode()
changes = {
    '.nav-tabs button.active {': '.nav-tabs button[data-view="session"] { min-width: max-content; }\n.nav-tabs button.active {',
    'data-view="session">演習</button>': 'data-view="session">学習・復習</button>',
    'セッションを始める': '学習・復習を始める',
    '次のセッション：': '次の学習・復習：',
    'セッションが完了しました。': '学習・復習が完了しました。',
    '1セッションの出題項目数': '1回の出題項目数',
    'セッションを中断しますか？': '学習・復習を中断しますか？',
}
for old, new in changes.items():
    assert old in html and new not in html
    html = html.replace(old, new)
restored = html
for old, new in reversed(list(changes.items())):
    restored = restored.replace(new, old)
assert restored.encode() == raw
for script in re.findall(r"<script(?:\s[^>]*)?>(.*?)</script>", html, re.S):
    subprocess.run(["node", "--check"], input=script, text=True, check=True)
target.write_bytes(html.encode())
