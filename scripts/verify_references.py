#!/usr/bin/env python3
"""Compare structured citation keys and optionally supplied public records offline."""
import argparse
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path


def clean(value):
    if not isinstance(value, (str, int)) or isinstance(value, bool):
        raise ValueError("Provide text or an integer. Supply authors as one ordered string.")
    return " ".join(unicodedata.normalize("NFC", str(value)).casefold().split())


def doi(row):
    return re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", clean(row.get("doi", "")))


def check(data):
    issues, exceptions, records = [], [], []
    by_key, by_doi, registry = defaultdict(list), defaultdict(list), {}
    seen, used = set(), set()

    def flag(kind, ids, **details):
        issues.append(dict(issue=kind, ids=ids, **details))

    if not isinstance(data, dict):
        raise ValueError("Expected an object")
    for group in ("registry", "references", "citations"):
        rows = data.get(group, [] if group == "registry" else None)
        if not isinstance(rows, list) or not all(isinstance(x, dict) for x in rows):
            raise ValueError("Expected a list of objects for " + group)
        for row in rows:
            if group == "registry":
                d = doi(row)
                if not d or d in registry:
                    raise ValueError("Missing or repeated registry DOI")
                registry[d] = row
                continue
            rid = row["id"]
            if not clean(rid) or clean(rid) in seen:
                raise ValueError("IDs must be unique and nonempty")
            seen.add(clean(rid))
            if clean(row.get("exception", "")):
                exceptions.append({"id": rid, "reason": row["exception"]})
                continue
            key = clean(row["key"])
            if not key:
                raise ValueError("Empty key")
            if group == "citations":
                used.add(key)
                matches = by_key.get(key, [])
                if not matches:
                    flag("MISSING_REFERENCE", [rid])
                elif len(matches) > 1:
                    flag("AMBIGUOUS_CITATION", [rid] + matches)
                continue
            by_key[key].append(rid)
            d = doi(row)
            if d:
                by_doi[d].append(rid)
            match = registry.get(d, {})
            fields = []
            status = clean(match.get("status", "unknown")) or "unknown"
            for field in ("title", "authors", "year", "venue", "volume", "issue", "pages", "edition"):
                if match.get(field) and row.get(field):
                    fields.append(field)
                    if clean(row[field]) != clean(match[field]):
                        flag("METADATA_DIFFERENCE", [rid], field=field)
            if status not in ("unknown", "no notice found", "unchecked"):
                flag("REVIEW_PUBLICATION_NOTICE", [rid], status=status)
            records.append({"id": rid, "registry_record_supplied": bool(match),
                            "compared_fields": fields, "supplied_status": status})
    for key, ids in by_key.items():
        if len(ids) > 1:
            flag("REPEATED_KEY", ids)
        if key not in used:
            flag("UNUSED_IN_SUPPLIED_TEXT", ids)
    for d, ids in by_doi.items():
        if len(ids) > 1:
            flag("REPEATED_DOI", ids)
        if not re.fullmatch(r"10\.\d{4,9}/\S+", d):
            flag("CHECK_DOI_SYNTAX", ids)
    return {"issues": issues, "exceptions": exceptions, "records": records,
            "citation_count": len(data["citations"]), "reference_count": len(data["references"]),
            "limits": "Offline comparison only. No live verification, prose parsing or semantic assessment."}


def self_test():
    sample = {"citations": [{"id": "c1", "key": "Gray 2021"}, {"id": "c2", "key": "X 2000"},
                            {"id": "c3", "exception": "personal communication"}],
              "references": [{"id": "b1", "key": "GRAY 2021", "doi": "https://doi.org/10.0000/DEMO", "title": "Pilot"},
                             {"id": "b2", "key": "Gray 2021", "doi": "10.0000/demo"},
                             {"id": "b3", "key": "Smith 2022", "doi": "invalid"}],
              "registry": [{"doi": "10.0000/demo", "title": "Another study", "status": "retracted"}]}
    report = check(sample)
    assert {i["issue"] for i in report["issues"]} == {
        "AMBIGUOUS_CITATION", "MISSING_REFERENCE", "REPEATED_KEY", "REPEATED_DOI",
        "METADATA_DIFFERENCE", "REVIEW_PUBLICATION_NOTICE", "UNUSED_IN_SUPPLIED_TEXT", "CHECK_DOI_SYNTAX"}
    assert len(report["exceptions"]) == 1
    assert report["records"][2]["supplied_status"] == "unknown"
    assert not check({"citations": [{"id": "c", "key": "Jones 2024a"}],
                      "references": [{"id": "r", "key": "Jones 2024a"}]})["issues"]
    print("Reference checks passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif args.input:
        try:
            print(json.dumps(check(json.loads(args.input.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2))
        except (ValueError, KeyError, TypeError, OSError) as exc:
            parser.error(str(exc))
    else:
        parser.error("Provide input JSON or --self-test")
