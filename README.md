# Academic Verification

[![Tests](https://github.com/davidadamjeff/academic-verification/actions/workflows/tests.yml/badge.svg)](https://github.com/davidadamjeff/academic-verification/actions/workflows/tests.yml)

**An exact quote—or a real DOI—does not prove a source supports a claim.**

Academic Verification is an agent skill that catches stretched citations, missing negations, wrong page references, and unmet assignment criteria before you submit. Its default report separates source verification (**Deep**) from rubric assessment (**Examiner**), followed by an optional **Revise** step that turns verified findings into edits.

For high-stakes drafts, pair it with [cross-agent](https://github.com/davidadamjeff/cross-agent) to run independent blind reviews across ChatGPT/Codex, Claude (Code), and Gemini (Antigravity) using your existing subscriptions.

**[Try the 20-minute Python workshop](workshops/quote_check/README.md)** · [ChatGPT](#install-in-chatgpt) · [Claude Code](#claude-code) · [Codex](#codex)

## Install in ChatGPT

**[Download skill.zip (v1.0.2)](https://github.com/davidadamjeff/academic-verification/releases/download/v1.0.2/skill.zip)** · [View the release](https://github.com/davidadamjeff/academic-verification/releases/tag/v1.0.2)

1. Download **skill.zip** above. Keep the ZIP intact for upload. You can skip the two “Source code” downloads on GitHub.
2. In ChatGPT, open **Plugins → Skills → Add → Upload from your computer**. Select **skill.zip** and follow the prompts.
3. Check that **Academic Verification** appears under **Installed**. In a new chat, try the request below.

> Use Academic Verification. Before we start, tell me the default review mode and ask what I want you to check.

Expect **Deep + Examiner** and a request for the missing materials and your preferred report language. Use your own language.

**No Skills tab or upload option?** Availability depends on your account and workspace. Check the [ChatGPT Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). To try one review without installing, extract the ZIP, attach `SKILL.md` and the files in `references` and `templates` to a chat that accepts files, and ask the assistant to follow them. Ask it to flag any file it cannot read.

## Other ways to install

### Claude Code

With Git installed, clone the repository into your personal skills directory.

```sh
mkdir -p "$HOME/.claude/skills"
git clone https://github.com/davidadamjeff/academic-verification.git "$HOME/.claude/skills/academic-verification"
```

Open Claude Code and enter `/academic-verification`. See the [Claude Code skills guide](https://code.claude.com/docs/en/skills). If you already cloned the skill, update it with `git pull --ff-only` from the existing folder.

### Codex

Extract the release ZIP and place its `academic-verification` folder under `~/.agents/skills/`. Check that [SKILL.md](SKILL.md) is directly inside that folder. Start a new Codex conversation and enter `$academic-verification`.

## Request a review

> Run Academic Verification on my draft. Use the attached sources and course instructions. Ask me for anything missing before you deliver the report.

- Paste text, attach a Word document or PDF, or share an accessible Google Docs, Drive or other file link. Provide the assignment brief, marking rubric, AI policy and cited literature where available. Use only material you are allowed to share. Keep student work out of public GitHub issues.
- Write in your preferred language. The assistant confirms the report language separately and preserves the manuscript language. It announces **APA 7** by default, follows other specified requirements and asks when the edition is in doubt.
- If you want help applying a school template, supply the template and request that as a separate step.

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

### Try it with a support reply

A draft reply claims a 20% improvement. The number appears in the source. What did the team actually measure? In the [quote-check workshop](workshops/quote_check/README.md), you can run the checker on four fictional quotes, build a review tool and compare your decisions with a worked solution. No skill installation or account is required to run the Python examples.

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

## Development approach

I built Academic Verification with ChatGPT, Codex, Claude and Claude Code. I kept literal text checks in [a small Python script](scripts/verify_quotes.py) so anyone can repeat them. Deciding whether a passage supports a claim takes a second step. The [evidence matrix](templates/report.md) puts the claim, source and reasoning together for a reader to challenge.

[Review scenarios](tests/scenarios.md) · [Change log](CHANGELOG.md) · [MIT license](LICENSE)
