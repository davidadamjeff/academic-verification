"""Run from the repository root with python3 -m unittest discover -s tests."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from verify_quotes import verify
from verify_references import check


class ReviewTests(unittest.TestCase):
    def test_negation_and_location(self):
        page = dict(source_id="A", locator="7", text="We did not measure retention.")
        claims = [dict(id=i, source_id=source, locator="7", quote=quote)
                  for i, (source, quote) in enumerate([
                      ("A", "did measure retention"), ("B", "did not measure retention"),
                      ("A", "did not measure retention")])]
        result = verify(dict(pages=[page], quotes=claims))
        self.assertEqual([r["status"] for r in result["results"]],
                         ["NO_MATCH", "PAGE_UNAVAILABLE", "MATCHED_IN_PAGE_TEXT"])

    def test_ambiguous_page(self):
        page = dict(source_id="A", locator="7", text="test")
        with self.assertRaises(ValueError):
            verify(dict(pages=[page, page], quotes=[]))

    def test_two_directions_and_exception(self):
        r = check(dict(citations=[dict(id="C1", key="Test 2024a"),
                                  dict(id="C2", exception="personal communication")],
                       references=[dict(id="B1", key="Test 2024b")]))
        self.assertEqual({i["issue"] for i in r["issues"]},
                         {"MISSING_REFERENCE", "UNUSED_IN_SUPPLIED_TEXT"})
        self.assertEqual(r["exceptions"][0]["id"], "C2")
        self.assertEqual(r["records"][0]["supplied_status"], "unknown")

    def test_doi_conflict(self):
        r = check(dict(citations=[dict(id="C", key="Example 2025")],
                       references=[dict(id="B", key="Example 2025", year=2025,
                                        doi="https://doi.org/10.0000/DEMO")],
                       registry=[dict(doi="10.0000/demo", year=2024, status="correction")]))
        self.assertEqual({i["issue"] for i in r["issues"]},
                         {"METADATA_DIFFERENCE", "REVIEW_PUBLICATION_NOTICE"})

    def test_local_links(self):
        for file in ROOT.rglob("*.md"):
            for url in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
                if not url.startswith(("https://", "#")):
                    self.assertTrue((file.parent / url).is_file(), (file, url))

    def test_disclosure_defaults(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        guide = (ROOT / "templates/ai-disclosure.md").read_text(encoding="utf-8")
        report = (ROOT / "templates/report.md").read_text(encoding="utf-8")
        self.assertIn("including during Revise", skill)
        self.assertIn("Never infer a violation", guide)
        self.assertIn("approves that exact wording", guide)
        self.assertIn("complete short fill-in template", report)
        self.assertIn("complete short fill-in template", skill)
        self.assertIn("[tool and provider]", guide)
        self.assertIn("Parker and Becker (2026)", guide)
        self.assertIn("only if read and used", guide)
        self.assertNotIn("give prompts only", skill)
        self.assertNotIn("individualized sentences by default", skill)

    def test_reading_links(self):
        s = (ROOT / "templates/ai-disclosure.md").read_text(encoding="utf-8")
        for fmt in ("full", "pdf"):
            self.assertIn("https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1827603/" + fmt, s)


if __name__ == "__main__":
    unittest.main()
