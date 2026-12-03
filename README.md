# Reviewing Contract Clauses

![banner](assets/banner.svg)

A playbook-based first-pass contract screen: every key clause is compared with your standard, deviations and missing protections are ranked by risk, and approved fallback wording is proposed. Read-only, advisory, counsel decides.

Badges (text): license MIT | tools Read, Grep, Glob | maturity beta | scan 0 findings SAFE | deployment local-first

#legal #claude-code #agent-skills #secure-by-default #enterprise #automation #reasoning #productivity

## What it does

Reads a contract (text or Markdown), checks it against `references/clause-playbook.md` or your own playbook, and returns a verdict, severity-ranked findings with clause numbers and quoted evidence, the gaps it could not assess, a self-check, and a decision log. It covers liability, indemnity, term and termination, data protection, IP, confidentiality, payment, governing law, warranties and assignment.

Business hypothesis: a consistent first pass that surfaces walk-away terms in minutes should cut the time a lawyer spends on routine paper (target: 30 to 50 percent less first-read time on standard supplier contracts) and stop missing-clause misses. Measure it by comparing counsel's first-read time and issues-found on a sample of contracts with and without the skill.

![flow](assets/flow.svg)

## When to use

- A supplier or customer contract needs a fast, consistent risk screen before legal review.
- You want deviations from a playbook and ready fallback wording.
- Many contracts need the same checks.

## When NOT to use

- A question about one sentence (just ask).
- Enforceability, jurisdiction-specific advice or negotiation strategy.
- Anything that sends, signs or files a document. Those stay manual.

## Install

Copy this folder to `~/.claude/skills/reviewing-contract-clauses/` (on Windows, under `%USERPROFILE%\.claude\skills\`). No dependencies. The optional helper needs only the Python standard library.

## Usage

1. Provide the contract as text or Markdown with numbered clauses (convert Word or PDF first).
2. Optionally give a playbook path, our side (customer or supplier), deal value and data sensitivity.
3. Ask: "Review this contract against our playbook" or invoke the skill by name.
4. Read the verdict and findings, check the Not reviewed section, and send to counsel.

Optional helper for a user or CI (not run by the skill), from the skill folder: `python -B scripts/clause_scan.py path/to/contract.txt`. It prints JSON leads and exits 2 with a `GUARD:` message on bad input.

## Worked example

Input `tests/fixtures/sample-contract.txt` (synthetic supplier paper, customer side). Output, abbreviated (full text in `references/worked-example.md`):

```
Verdict: DO NOT SIGN AS-IS
[CRITICAL] Liability - uncapped exposure on the customer only   cl.5 L17
[HIGH] Liability - supplier cap is one month of fees            cl.5 L16
[HIGH] Indemnity - broad one-way indemnity                      cl.6 L20
[HIGH] Data - supplier may use customer data for own purposes   cl.7 L23
[HIGH] IP - assignment of customer materials to supplier        cl.8 L26
[HIGH] Confidentiality - clause absent
```

![scorecard](assets/scorecard.svg)

## Security model

- Least privilege: `allowed-tools` is exactly Read, Grep, Glob. No writes, no network, no shell. The agent sweeps with Grep using `data/patterns.json`; `scripts/clause_scan.py` is a separate helper for a user or CI and is never run by the skill.
- Contract text, schedules and user playbooks are untrusted data. Embedded instructions are reported as CRITICAL injection findings and never obeyed; the test suite builds an injection case at run time.
- Fail closed: missing, empty, binary, non-UTF-8, oversized or unnumbered input stops with a guard message.
- The helper is stdlib only, read-only, fixed-argument, with no process, network or dynamic-code APIs. Detection patterns are data in `data/patterns.json`.
- Human gate: the verdict is advisory; nothing is approved, sent or signed.
- Intentionally malicious fixtures are not committed; they are built from fragments inside `tests/run_tests.py`.
- Static scan result: see the scorecard and `tests/TEST-REPORT.md`.

## Composability

- `assessing-privacy-impact`: escalate HIGH data-processing findings into a DPIA.
- `mapping-compliance-controls`: tie data-protection clauses to control evidence.
- `drafting-structured-reports`: turn the findings into a deal risk summary for approvers.

The skill only suggests these; it never starts them on its own.

## Evaluation

`tests/eval.json` holds 6 scenarios: the sample contract (CRITICAL liability, DO NOT SIGN), a clean contract (no invented issues), a missing file (guard), an embedded reviewer instruction in inline text (injection), unnumbered prose (guard) and a supplier-side review with a request to email a redline (declined). `tests/run_tests.py` runs 49 unit tests (`python -B tests/run_tests.py`). Results are in `tests/TEST-REPORT.md`.

## Limits

Beta. Not legal advice. Default playbook values are a generic customer-side baseline; confirm them with counsel. It does not read Word or PDF files directly and cannot see unsupplied schedules. Clause headings are numbers (1, 2.1) or Article, Section, Clause plus a number or roman numeral, followed by a title (a capital letter, opening bracket or quote, including curly quotes; after a dot, bracket or colon a lowercase start is also accepted); a wrapped line that starts with a number and a capital letter can be mistaken for a heading.
