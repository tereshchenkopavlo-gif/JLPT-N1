"""Reproduce an offline HTML preview from exact, reviewed reading revisions."""
import argparse
import hashlib
import json
import re
from pathlib import Path


READING_FIELDS = ("id", "title", "ja", "uk", "contextNotes", "questions")
EDITABLE_FIELDS = {"ja", "uk", "contextNotes", "questions"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def case_digest(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True).encode())


def serialized(row):
    return json.dumps(row, ensure_ascii=False, separators=(",", ":"))


def reading_case(row):
    return {field: row[field] for field in READING_FIELDS}


def apply(source, manifests):
    html = source.decode()
    marker = re.search(r"\bconst readingBank\s*=\s*", html)
    if marker is None:
        raise ValueError("Missing readingBank")
    start = marker.end()
    bank, end = json.JSONDecoder().raw_decode(html, start)
    identified = [row for group in bank.values() for row in group if "id" in row]
    by_id = {row["id"]: row for row in identified}
    if len(by_id) != len(identified):
        raise ValueError("Duplicate reading ID in HTML")

    source_sha = digest(source)
    raw = html[start:end]
    seen = set()
    replacements = []
    for manifest in manifests:
        expected_source = manifest.get("sourceHtmlSha256", manifest.get("candidateHtmlSha256"))
        if (manifest["schemaVersion"] != 1 or
                manifest["status"] != "reviewed_revision_pending_integration" or
                expected_source != source_sha):
            raise ValueError("Handoff status, schema, or source HTML SHA-256 does not match")
        for text in manifest["texts"]:
            key = text["id"]
            if key in seen or key not in by_id:
                raise ValueError(f"{key}: duplicate handoff or missing reading ID")
            seen.add(key)
            row = by_id[key]
            if case_digest(reading_case(row)) != text["sourceCaseSha256"]:
                raise ValueError(f"{key}: source case changed")
            revised = row.copy()
            fields = set()
            for update in text["replacements"]:
                field = update["field"]
                if field not in EDITABLE_FIELDS or field in fields:
                    raise ValueError(f"{key}: unexpected or duplicate field {field}")
                fields.add(field)
                value = update["value"]
                if (case_digest(row[field]) != update["sourceSha256"] or
                        case_digest(value) != update["reviewedSha256"]):
                    raise ValueError(f"{key}: SHA-256 mismatch for {field}")
                revised[field] = value
            if not fields or case_digest(reading_case(revised)) != text["reviewedCaseSha256"]:
                raise ValueError(f"{key}: reviewed case mismatch")
            before, after = serialized(row), serialized(revised)
            if raw.count(before) != 1 or after in raw:
                raise ValueError(f"{key}: reading row is not uniquely replaceable")
            raw = raw.replace(before, after, 1)
            row.update(revised)
            replacements.append((before, after, len(fields)))

    if not replacements or json.loads(raw) != bank:
        raise ValueError("Patched reading bank differs from the checked records")
    rollback = raw
    for before, after, _ in reversed(replacements):
        if rollback.count(after) != 1:
            raise ValueError("Patched row is not uniquely reversible")
        rollback = rollback.replace(after, before, 1)
    if rollback != html[start:end]:
        raise ValueError("Rollback differs from source bytes")
    preview = (html[:start] + raw + html[end:]).encode()
    return preview, len(seen), sum(count for _, _, count in replacements)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("handoffs", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        manifests = [json.loads(path.read_bytes()) for path in args.handoffs]
        preview, texts, fields = apply(args.source.read_bytes(), manifests)
        with args.output.open("xb") as file:
            file.write(preview)
    except (KeyError, TypeError, ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps({"texts": texts, "fields": fields, "sha256": digest(preview)}))


if __name__ == "__main__":
    main()
