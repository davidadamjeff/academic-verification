#!/usr/bin/env python3
"""Check contiguous excerpts against declared source/page text, not semantic support."""
import argparse
import json
import re
import unicodedata
from pathlib import Path

def normalize(s):
    if not isinstance(s, str):
        raise ValueError("Text, quote and locators must be strings")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()

def verify(data):
    pages = {}
    for page in data["pages"]:
        key = (page["source_id"], page["locator"])
        if key in pages:
            raise ValueError(f"Duplicate source/locator: {key}")
        pages[key] = normalize(page["text"])
    results = []
    ids = set()
    for item in data["quotes"]:
        qid = item["id"]
        if qid in ids:
            raise ValueError(f"Duplicate quote ID: {qid}")
        ids.add(qid)
        key = (item["source_id"], item["locator"])
        quote = normalize(item["quote"])
        if not quote:
            status = "EMPTY_QUOTE"
        elif key not in pages:
            status = "PAGE_UNAVAILABLE"
        elif not pages[key]:
            status = "PAGE_TEXT_EMPTY"
        elif quote in pages[key]:
            status = "MATCHED_IN_PAGE_TEXT"
        else:
            status = "NO_MATCH"
        results.append({"id": qid, "source_id": key[0], "locator": key[1], "status": status})
    return {"results": results, "checked_quotes": len(results),
            "matched_quotes": sum(r["status"] == "MATCHED_IN_PAGE_TEXT" for r in results),
            "limitations": "Literal containment only; no verification of page identity, authenticity, OCR accuracy, or claim support."}

def self_test():
    data = {"pages": [{"source_id": "A", "locator": "p. 7", "text": "The study\nfound no effect. Café."},
                      {"source_id": "A", "locator": "p. 8", "text": ""}],
            "quotes": [
                {"id": 1, "source_id": "A", "locator": "p. 7", "quote": "The study found no effect."},
                {"id": 2, "source_id": "A", "locator": "p. 7", "quote": "The study found an effect."},
                {"id": 3, "source_id": "A", "locator": "p. 9", "quote": "Café."},
                {"id": 4, "source_id": "A", "locator": "p. 7", "quote": "Cafe\u0301."},
                {"id": 5, "source_id": "A", "locator": "p. 7", "quote": " "},
                {"id": 6, "source_id": "A", "locator": "p. 8", "quote": "Café."}]}
    result = verify(data)
    assert [r["status"] for r in result["results"]] == [
        "MATCHED_IN_PAGE_TEXT", "NO_MATCH", "PAGE_UNAVAILABLE",
        "MATCHED_IN_PAGE_TEXT", "EMPTY_QUOTE", "PAGE_TEXT_EMPTY"]
    assert result["matched_quotes"] == 2
    print("Self-test passed (6 quote cases).")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif args.input:
        try:
            print(json.dumps(verify(json.loads(args.input.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2))
        except (ValueError, KeyError, TypeError, OSError) as exc:
            parser.error(str(exc))
    else:
        parser.error("Provide input JSON or --self-test")
