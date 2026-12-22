# Academic Verification

An AI skill for checking what your sources actually say and how well your work meets an assignment brief. Use it with a paper, project proposal, thesis or a single paragraph. The default review has two sections, **Deep** and **Examiner**. You decide whether to **Revise**.

## Start here

Copy this request into an assistant that supports installing skills from GitHub.

> Install the academic-verification skill from https://github.com/davidadamjeff/academic-verification using SKILL.md at the root and its supporting folders. If you cannot install it, tell me and use the workflow for this chat if you can access the files.

**Manual setup.** [Download the release](https://github.com/davidadamjeff/academic-verification/releases/latest) and extract the source archive. In a skill directory, name the extracted folder `academic-verification` with [SKILL.md](SKILL.md) directly inside. For example, in Codex place it under `~/.agents/skills/` and start a new session. If your app offers skill uploads, follow its [installation instructions](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). A web link alone cannot enable missing installation features.

**One chat only.** Attach the extracted instructions, references and templates to a chat that accepts files. Ask it to follow SKILL.md for this review. The optional Python checks can be done manually. Ask which files the assistant could read.

## Request a review

> Run Academic Verification on my draft. Use the attached sources and course instructions. Ask me for anything missing before you deliver the report.

- Paste text, attach a Word document or PDF, or share an accessible Google Docs, Drive or other file link. Provide the assignment brief, marking rubric, AI policy and cited literature where available. Use only material you are allowed to share. Keep student work out of public GitHub issues.
- Speak your own language. The assistant confirms the report language separately and preserves the manuscript language. It announces **APA 7** by default, follows other specified requirements and asks when the edition is in doubt.
- If relevant, the assistant offers to put your work into your school's template. Supply the actual template if you want this. A review leaves the original alone.

## What you get

| Step | Result |
| --- | --- |
| **Deep** | A prioritized report with a claim-by-claim [evidence matrix](templates/report.md), short supporting or conflicting excerpts, page locations, citation and reference matching, APA, DOI and publication checks, critical analysis and a second pass. |
| **Examiner** | A separate [criterion-by-criterion review](references/examiner.md) showing evidence, gaps and next steps. Without the brief, the assessment is provisional. |
| **Revise** | An optional follow-up with specific edits, a separate change log and a recheck. Changes go into a copy unless you authorize editing the original. |

For a shorter review, ask for **Quick** (formal checks and obvious risks), **Standard** (cited claims and references) or **Examiner only**. See [all modes](SKILL.md).

### A small example

A fictional study on page 7 says “The study did not measure retention.” A draft quotes it as “The study did measure retention” and concludes that training improved retention.

**Deep** flags the missing word “not” and the unsupported conclusion separately. **Examiner** checks whether the assignment calls for a measured outcome. **Revise** can then propose a precise correction, such as “The study did not assess whether training affected retention.”

### AI use and authorship

The [AI disclosure check](templates/ai-disclosure.md) flags wording that could exaggerate or minimize what AI did. For example, “help with analysis” could mean proofreading the analysis section or interpreting data. The assistant asks what happened before comparing it with your course rules. If your disclosure is missing or blank, the report offers a short, complete fill-in template with an optional reflection on Parker and Becker (2026), a reference and both reading links. Course rules take priority. Review the brackets and keep the citation only if you read and used the paper. Even during Revise, the assistant waits for your approval before inserting text.

Optional reading on researcher judgment and AI literacy by Parker and Becker (2026), a peer-reviewed, open-access article in *Frontiers in Education*. [Full text](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1827603/full) · [Download PDF](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1827603/pdf). It is suggested in the report and never automatically added to your paper.

## Limits and checks

Access depends on the assistant and your file permissions. An inaccessible source remains unverified. A valid DOI cannot establish that a claim is supported. A second reading can still miss errors. The review cannot certify originality, confer a grade or guarantee compliance.

The optional Python 3 helpers compare supplied structured data locally without network requests or external dependencies. The assistant performs source interpretation and any available live lookups. See the [quotation](references/evidence-verification.md) and [reference](references/apa-7.md) input examples. Your host application's own data handling still applies.

```sh
python3 scripts/verify_quotes.py --self-test
python3 scripts/verify_references.py --self-test
python3 -m unittest discover -s tests -v
```

[Review scenarios](tests/scenarios.md) · [Change log](CHANGELOG.md) · [MIT license](LICENSE)
