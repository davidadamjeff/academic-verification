# Can an exact quote still mislead a customer?

**20 minutes · Python 3 · Codex or Claude Code · Fictional support case**

You’re reviewing this AI-generated reply before it goes to a customer.

> Our new training reduced repeat contacts by 20%.

The assistant cites page 1 of a pilot report.

> Our target was to reduce repeat contacts by 20%. The pilot tracked attendance only.

**Would you send the reply?** Write down your decision before you run any code. By the end, you’ll have a small tool that tells a reviewer what to check next and a reply you can defend with evidence.

You’ll need a terminal and basic Python skills. You can also work without an AI assistant. The [input](pilot.json), [checker](../../scripts/verify_quotes.py) and [reference solution](solution.py) run locally with the Python standard library. Run all commands from the repository root after cloning.

## 1. Predict what the checker will find · 3 minutes

You only have page 1. For each row, predict whether the wording appears on the cited page, differs from the text, or cannot be checked. Then decide which evidence you would use in your reply.

| ID | Page | Quotation |
| --- | --- | --- |
| A | 1 | “reduce repeat contacts by 20%” |
| B | 1 | “reduced repeat contacts by 20%” |
| C | 2 | “The pilot tracked attendance only.” |
| D | 1 | “The pilot tracked attendance only.” |

## 2. Run the checker · 5 minutes

Clone a fresh copy or download the repository as a ZIP and open the extracted folder. If you already have the project open, start with the self-test.

```sh
git clone https://github.com/davidadamjeff/academic-verification.git quote-workshop
cd quote-workshop
python3 scripts/verify_quotes.py --self-test
python3 scripts/verify_quotes.py workshops/quote_check/pilot.json
```

Compare A with B. How much does one letter change the meaning? Now compare C with D. Why did identical words produce different results?

## 3. Build a review tool · 8 minutes

Open the repository in Codex or Claude Code. Give the assistant just the checker and fictional input for this exercise. Try this prompt or implement it yourself.

> Read scripts/verify_quotes.py and workshops/quote_check/pilot.json. Create triage.py at the repository root. Import verify from scripts.verify_quotes. Read the input file named on the command line. Print each ID, the original status and one action for a reviewer. A text match still needs context review. Give different actions for a missing page, an empty page, an empty quotation and a wording mismatch. Route unknown statuses to manual review. Keep the checker and sample data unchanged. Write and run tests, then show me the results. Work without looking at the reference solution.

```sh
python3 triage.py workshops/quote_check/pilot.json
```

Inspect the code. Where does it decide what to do with an unfamiliar status? What would happen if the assistant treated a match as approval to send?

**Change one thing.** Copy the input to `trial.json` in the repository root. Add this second object to the `pages` array, with a comma between the objects.

```json
{"source_id": "pilot", "locator": "p. 2", "text": ""}
```

Predict which row will change, then run `python3 triage.py trial.json`. If the file fails to load, check it with `python3 -m json.tool trial.json`.

## 4. Write the customer reply · 4 minutes

Write two sentences. Tell the customer what the team measured and what evidence you would need to claim an improvement. Compare your reply with your first decision.

**Try a new case without assistance.** A quarterly plan says, “We forecast revenue of $2 million for Q3.” An assistant quotes “revenue of $2 million” and reports that the team earned that amount. What would you send, and which record would you ask to see?

[Check your answers and run the reference solution](facilitator.md)
