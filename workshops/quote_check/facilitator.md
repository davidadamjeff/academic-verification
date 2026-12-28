# Answer key and facilitator notes

[Return to the workshop](README.md)

Ask learners to keep their first decision visible. When they compare it with their final reply, ask which piece of evidence changed their mind or confirmed their reasoning.

## Run the reference solution

From the repository root, run the following commands. The first runs the example without creating a learner file. The second tests the reference implementation.

```sh
python3 -m workshops.quote_check.solution workshops/quote_check/pilot.json
python3 -m unittest discover -s tests -p test_quote_workshop.py -v
```

| ID | Checker status | What a reviewer should notice |
| --- | --- | --- |
| A | `MATCHED_IN_PAGE_TEXT` | Read the preceding words, “Our target was to”. The percentage describes an aim. |
| B | `NO_MATCH` | Adding a “d” turns the target into an apparent outcome and changes the quotation. |
| C | `PAGE_UNAVAILABLE` | Request page 2. The same words on page 1 cannot verify a quotation attributed to page 2. |
| D | `MATCHED_IN_PAGE_TEXT` | This sentence tells us what the pilot measured. |

With the empty second page, only C changes. Its status becomes `PAGE_TEXT_EMPTY`. The reviewer now has a page entry and needs to inspect the original page or its text extraction. An empty field alone cannot tell us whether the page itself was blank.

## Example reply

> Our pilot tracked attendance, and our goal was to reduce repeat contacts by 20%. We need comparable repeat-contact data from before and after the training to tell whether the rate fell.

If someone attributes a drop to training, ask what else might have changed. A before-and-after comparison alone leaves other explanations open.

## Check for transfer

For the revenue case, a defensible reply is “The Q3 plan forecast $2 million in revenue. We need the quarter’s actual revenue figures to know how much the team earned.” Ask for the Q3 financial results. A match for the quoted phrase would still leave the forecast unverified as an outcome.

| Check | Evidence to look for | If the learner gets stuck |
| --- | --- | --- |
| Preserve the evidence | The tool keeps all four IDs and statuses and sends unknown states for manual review. | Ask the learner to trace a single row from the checker to the output. |
| Choose the next action | C changes when page 2 is added. The learner can explain why the action changes. | Ask what the reviewer now has that was missing before. |
| Exercise judgment | The reply distinguishes the target from what was measured and names the missing data. | Have the learner read the whole sentence containing “20%” aloud. |
| Apply it independently | The learner catches the forecast error without a prompt and requests actual results. | Ask which word establishes the time and certainty of the claim. |

Record each decision as independent, prompted or unresolved. Revisit the most common point of confusion with a fresh example in the next session.
