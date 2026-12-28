"""Checks for the fictional pilot and the workshop reference solution."""
import json
import unittest
from pathlib import Path

from workshops.quote_check.solution import review_action, triage

PILOT = Path(__file__).resolve().parents[1] / "workshops" / "quote_check" / "pilot.json"


class WorkshopTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(PILOT.read_text(encoding="utf-8"))

    def test_pilot(self):
        rows = list(triage(self.data))
        self.assertEqual([(qid, status) for qid, status, _ in rows], [
            ("A", "MATCHED_IN_PAGE_TEXT"),
            ("B", "NO_MATCH"),
            ("C", "PAGE_UNAVAILABLE"),
            ("D", "MATCHED_IN_PAGE_TEXT"),
        ])
        self.assertIn("surrounding text", rows[0][2])
        self.assertIn("wording", rows[1][2])
        self.assertIn("Request", rows[2][2])

    def test_empty_page_changes_only_c(self):
        before = list(triage(self.data))
        self.data["pages"].append({"source_id": "pilot", "locator": "p. 2", "text": ""})
        after = list(triage(self.data))
        self.assertEqual(after[:2] + after[3:], before[:2] + before[3:])
        self.assertEqual(after[2][:2], ("C", "PAGE_TEXT_EMPTY"))
        self.assertIn("extraction", after[2][2])

    def test_empty_quote(self):
        self.data["quotes"][0]["quote"] = " "
        qid, status, action = next(triage(self.data))
        self.assertEqual((qid, status), ("A", "EMPTY_QUOTE"))
        self.assertIn("quotation", action)

    def test_unrecognized_status(self):
        self.assertEqual(review_action("NEW_STATUS"), "Send for manual review.")


if __name__ == "__main__":
    unittest.main()
