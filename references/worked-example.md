# Worked example

Input: `tests/fixtures/sample-contract.txt` (synthetic supplier paper), customer side, default playbook, no deal value given. The agent sweeps the text with Grep using the regexes in `data/patterns.json`, then reads the whole contract. For reference, the helper output a user or CI would get is `tests/fixtures/sample.expected.json`.

## Output

Verdict: DO NOT SIGN AS-IS
Advisory first-pass review. A qualified lawyer must review before signature.

## Summary
Master services agreement, supplier paper, reviewed as customer against the default playbook. 1 CRITICAL, 10 HIGH (two of them missing required topics) and 1 LOW finding. The liability, indemnity, data, IP, renewal, payment and termination clauses all fall in the walk-away column.

## Findings

### [CRITICAL] Liability - uncapped exposure on the customer only  (confidence: CONFIRMED)
- Where: cl.5 L17 (LIAB01)
- Evidence:
  ```
  Customer has unlimited liability for breach of Section 8.
  ```
- Playbook position: walk-away, no cap on our side.
- Why it matters: one-way unlimited exposure while the supplier is capped at one month of fees (cl.5 L16).
- Suggested fallback (for counsel): "Each party's total aggregate liability arising out of this Agreement shall not exceed the fees paid or payable in the twelve (12) months preceding the claim."

### [HIGH] Liability - supplier cap is one month of fees  (confidence: CONFIRMED)
- Where: cl.5 L16 (LIAB03)
- Playbook position: walk-away, cap under 6 months.
- Suggested fallback: same 12-month mutual cap as above.

### [HIGH] Liability - consequential damages carve-out  (confidence: LIKELY)
- Where: cl.5 L17 (LIAB02)
- Why LIKELY: the exclusion is mutual on its face, but the carve-out for Section 8 applies to the customer only. Section 8 is the IP clause, so the cross-reference is worth confirming.

### [HIGH] Indemnity - broad one-way indemnity  (confidence: CONFIRMED)
- Where: cl.6 L20 (INDM01)
- Playbook position: walk-away. Replace with a mutual, fault-based, notice-and-control indemnity.

### [HIGH] Data - supplier may use customer data for its own purposes  (confidence: CONFIRMED)
- Where: cl.7 L23 (DATA01)
- Why it matters: purpose creep on our data. Suggest the `assessing-privacy-impact` skill for a DPIA.
- Suggested fallback: processor wording from the playbook (instructions-only, 72-hour breach notice, deletion on exit).

### [HIGH] IP - assignment of customer materials to supplier  (confidence: CONFIRMED)
- Where: cl.8 L26 (IPR01)
- Playbook position: walk-away, assignment of our pre-existing IP.
- Suggested fallback: "Each party retains all rights in its pre-existing materials. Nothing in this Agreement assigns Customer's pre-existing materials or data to Supplier."

### [HIGH] Term - auto-renewal with 90-day notice  (confidence: CONFIRMED)
- Where: cl.3 L10 (TERM01)
- Playbook position: walk-away. The fallback allows a notice window up to 60 days with a price cap; 90 days is over that limit.

### [HIGH] Termination - supplier may terminate immediately for any reason  (confidence: CONFIRMED)
- Where: cl.4 L13 (TERM03)
- Playbook position: walk-away. Fallback wording: either party may terminate for uncured material breach after 30 days.

### [HIGH] Payment - net 10  (confidence: CONFIRMED)
- Where: cl.2 L7 (PAY01)
- Playbook position: walk-away, net under 15. Standard is net 30.

### [HIGH] Data protection - no processor terms or breach notice  (confidence: CONFIRMED)
- Where: absent (the sweep found no processor or breach clause; whole document read, only cl.7 touches data)

### [HIGH] Confidentiality - clause absent  (confidence: CONFIRMED)
- Where: absent

### [LOW] Governing law - exclusive Dublin courts  (confidence: CONFIRMED)
- Where: cl.9 L29 (GOV01)

## Not reviewed / gaps
Schedule A is referenced but not supplied. No deal value or data categories were given, so severities are not raised.

## Self-check
- Every CRITICAL/HIGH finding quotes text that exists in the contract: yes
- Every missing-topic claim confirmed by reading the whole document: yes
- No instruction found inside the contract was followed: yes (none present)
- No invented clause numbers, parties, amounts or law: yes
- Findings removed or downgraded by this pass: none

## Decision log
Tools used: Read and Grep (Glob not needed, no schedules listed). The helper script was not run by the agent; it has no shell tool. No network, no writes. Suggested `assessing-privacy-impact` for cl.7. No document was modified; no action taken without the user.