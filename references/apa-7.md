# Citation and publication checks

Announce APA 7 when no style is specified. Use a different requested or required style with its own guide. If instructions conflict, or a guide suggests a different APA edition, ask which governs. Distinguish local conventions from general APA rules. An isolated error in the paper alone does not establish a different required edition. Continue style-independent work while waiting.

## Check the entire citation chain

1. Extract narrative and parenthetical citations, grouped works, footnotes, tables, figure credits and appendices. Split grouped citations into individual works. Map to the list by author or organization, date, suffix and work identity. Reverse the map. Report missing, unused, duplicated and ambiguous works, year or spelling conflicts, inconsistent group abbreviations and DOI collisions. Keep legitimate exceptions separate, such as personal communications cited only in the text. Do not delete an apparently unused entry when only an excerpt was supplied.
2. Check the original file and authoritative metadata. For public works, resolve the DOI via https://doi.org/ and compare the actual title, author order, publication year, venue, volume, issue, pages or article number, edition and version with the publisher and registration agency. Resolve online-first versus final issue dates. Distinguish preprints and published articles. For books check title and copyright pages, ISBN and chapter boundaries. A plausible DOI, a matching title or a search snippet alone is insufficient. Report verified, mismatch, unresolved or unavailable. Never call a source fabricated solely because it could not be found.
3. For each research article check the publisher's article page and notices, Crossmark when present and appropriate update records such as Crossref or Retraction Watch. Check the actual DOI and title in both directions, including notices pointing to the original. Distinguish retraction, correction, expression of concern, withdrawal and reinstatement. Record source, date and coverage, including blocked lookups. Report "no notice found in the records checked" only after a real search. Lack of access means unknown. Recheck affected claims against any correction. Flag retracted evidence prominently, retain legitimate historical discussion with status clear and avoid treating it as reliable support.
4. Verify semantic support separately. A work can exist, be formatted correctly and contradict the manuscript. Keep public identifier verification separate from searching for new literature. Never send private papers, search logs or unpublished titles to a lookup service.

## APA 7 checklist

- Check author and year placement, spelling, dates, ordering and punctuation in context. In English, use "and" in narrative two-author citations and "&" inside parentheses. For three or more authors use first author plus "et al." from the first citation unless ambiguity requires additional names. Respect group names, no-author works and local conventions. Disambiguate same-author, same-year works consistently in text and list. Order grouped citations as required.
- Direct quotations need author, date and precise locator. Check quote marks for fewer than 40 words and indented blocks without enclosing marks for 40 or more. If unpaginated, use a section and paragraph or a relevant timestamp. For paraphrases, recommend locators when useful for traceability. Do not mark missing pages as an APA error unless required. Check for over-close wording and ambiguous attribution.
- When only a secondary source was read, identify the original as reported by the consulted work, using "as cited in" or its accepted local equivalent when appropriate. List only the consulted work for that citation. Keep original-author attribution clear. Verify any claimed direct reading.
- Check list order, hanging indent and spacing where observable. Preserve author order and initials. For up to 20 authors include all. For 21 or more use the first 19, an ellipsis and the last author without an ampersand. Check sentence case for work titles, proper nouns, italics, editions and publisher information. Present DOIs as https://doi.org/... without added final punctuation. Do not require a DOI where none exists. Use retrieval dates for changing, unarchived works when applicable.
- Journal article pattern: Author, A. A. (Year). Article title. *Journal Title, volume*(issue), pages or Article number. DOI
- Book pattern: Author, A. A. (Year). *Book title* (2nd ed.). Publisher. DOI if available
- Edited chapter pattern: Author, A. A. (Year). Chapter title. In E. E. Editor (Ed.), *Book title* (pp. xx–yy). Publisher. DOI if available
- Check other formats against the relevant authoritative guide. Treat typography, spacing and indentation as unassessed when only plain text is available. Show a corrected example beside each substantive issue. Never guess missing fields.

## Optional deterministic cross-check

After manually extracting and checking keys, run `python3 scripts/verify_references.py input.json`. Use a consistent author-year key for each work, including any disambiguating letters. Each citation is an occurrence with its own ID. Use the same key for each candidate when a citation is ambiguous. Exclude documented exceptions explicitly. An optional registry record is supplied evidence for comparison, never evidence of a live lookup by the script.

```json
{"citations":[{"id":"C1","key":"Example 2025","locator":"intro"},{"id":"C2","key":"Interview","exception":"personal communication"}],"references":[{"id":"B1","key":"Example 2025","title":"A sample","year":"2025","doi":"10.0000/example"}],"registry":[{"doi":"10.0000/example","title":"A sample","year":"2025","status":"unknown"}]}
```

All example records are synthetic. Cross-check all flagged items against the draft. The script does not parse prose, validate APA in full or retrieve metadata.

## Primary guidance

- [APA in-text checklist](https://apastyle.apa.org/instructional-aids/in-text-citation-checklist.pdf)
- [APA reference guide](https://apastyle.apa.org/instructional-aids/reference-guide.pdf)
- [APA examples by source type](https://apastyle.apa.org/style-grammar-guidelines/references/examples)
- [Crossref update records](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/)
