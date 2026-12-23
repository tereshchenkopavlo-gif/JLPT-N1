"""Extract exact example/translation pairs from adjudicated package fields."""
import hashlib
import json
import re
import sys
from pathlib import Path

html = Path(sys.argv[1]).read_bytes()
adjudication = json.loads(Path(sys.argv[2]).read_text())
details = json.JSONDecoder().raw_decode(re.split(rb"const VOCAB_DETAILS_BY_ID\s*=\s*", html, maxsplit=1)[1].decode())[0]
result = {"sourceSha256": hashlib.sha256(html).hexdigest(), "example": {}, "exercise": {}, "micro": {}}
for filename in sys.argv[3:]:
    package = json.loads(Path(filename).read_text())
    pid = package["package_id"]
    accepted = adjudication.get(pid, {}).get("verified_fields", {})
    for case in package["cases"]:
        card = case["case_id"].removeprefix("v_")
        if card not in accepted or card not in details:
            continue
        fields = accepted[card]
        reviewed = case["fields"].get("details", {})
        current = details[card]
        for i, (ja, uk) in enumerate(zip(reviewed.get("examples", []), reviewed.get("exampleTranslations", []))):
            required = (("examples", ja), ("exampleTranslations", uk))
            if all(value and (f"details.{k}" in fields or f"details.{k}[{i}]" in fields)
                   and i < len(current.get(k, ())) and current[k][i] == value
                   for k, value in required):
                records = result["example"].setdefault("v:" + card, [])
                evidence = {"package": pid, "index": i}
                if evidence not in records:
                    records.append(evidence)
print(json.dumps(result, ensure_ascii=False, indent=2))
