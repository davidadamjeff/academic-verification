# Evidence verification

## Source ledger

Assign S1, S2 and so on. Record author or organization, date, title, edition, chapter author, publisher or venue, version, DOI or stable link, accessible file label and inspected range. Distinguish original text, accepted manuscript, translation, secondary quotation, excerpt, abstract, OCR and missing source. Match the exact edition. Never transplant pagination. For books and papers record printed labels and 1-based PDF page indices separately. If pagination is absent, give a stable heading with paragraph or table identifier. For pasted text, use excerpt and paragraph numbers.

Read before and after the target, including methods, limits, table notes and contrary results where relevant. Check whether the author endorses, questions, quotes or rejects the passage. Record short exact excerpts, one contiguous piece per entry. Keep spelling, punctuation and qualifiers. Mark display omissions. Preserve source-language text. Distinguish an author's report of earlier research from an inspected original. Never reconstruct unavailable text.

## Evidence map

Give every atomic claim an ID such as C1. Use one matrix row per claim and source link, including adverse evidence. A row without an available source must remain visible. Distinguish a source assertion, synthesis, user-reported fact, proposal and unresolved claim. Link every premise of a synthesis. Treat a plan as a proposal until execution is documented.

Check the quote against the page, then check what the passage entails. A string can match while a claim reverses its meaning. Inspect ambiguous scans and page labels visually or mark uncertain. Record quote checks as text matched, visually confirmed, no match, unavailable or not applicable. A paraphrase in the draft does not require verbatim agreement. Verify the internal excerpt that supports it.

Assign one overall verdict per claim after reconciling all links.

- Supported requires appropriate provenance and support at the stated strength.
- Partially supported indicates a narrower scope, missing premise or overstatement. Specify the boundary.
- Contradicted requires affirmative evidence of inconsistency. Silence alone is insufficient.
- Unverified covers missing material, unresolved conflict or uncertain provenance.
- Not applicable covers explicit proposals or personal observations outside literature verification. Record the provenance separately.

Preserve disagreement. Keep original and revised verdicts separate. Recount IDs after editing. Never turn evidence-link totals into claim counts or extrapolate a sample. If the denominator cannot be established, say so. Disclose extraction gaps, unavailable pages, conflicting editions, unreconciled checks and reviewer limitations.

## Optional local checks

Use Python 3 when available. Keep temporary JSON private and discard it after use. No scripts require network access. Use equivalent manual checks if unavailable and describe what actually ran.

Run `python3 scripts/verify_quotes.py input.json` with this synthetic input.

```json
{"pages":[{"source_id":"S1","locator":"print 5 / PDF 7","text":"The survey did not measure retention."}],"quotes":[{"id":"Q1","source_id":"S1","locator":"print 5 / PDF 7","quote":"did not measure retention"}]}
```

The script matches contiguous text after NFC and whitespace normalization only. It cannot authenticate a page, resolve OCR or evaluate meaning. Inspect failures in the original. Never modify a quotation to force a match.
