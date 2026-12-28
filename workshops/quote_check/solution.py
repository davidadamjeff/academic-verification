"""Reference solution. Run from the repository root with python3 -m workshops.quote_check.solution FILE."""
import argparse
import json
from pathlib import Path

from scripts.verify_quotes import verify

ACTIONS = {
    "MATCHED_IN_PAGE_TEXT": "Read the surrounding text before using this claim.",
    "NO_MATCH": "Compare the wording with the cited page.",
    "PAGE_UNAVAILABLE": "Request the cited page.",
    "PAGE_TEXT_EMPTY": "Inspect the page and check text extraction.",
    "EMPTY_QUOTE": "Ask for the missing quotation.",
}


def review_action(status):
    return ACTIONS.get(status, "Send for manual review.")


def triage(data):
    for result in verify(data)["results"]:
        status = result["status"]
        yield result["id"], status, review_action(status)


def main():
    parser = argparse.ArgumentParser(description="Suggest a review action for each quote.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        for row in triage(data):
            print(*row, sep=" | ")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
