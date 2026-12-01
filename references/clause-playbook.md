# Clause playbook (default)

Written from the customer side. See the supplier-side mapping below. Used when the user supplies no playbook of their own. If the user gives a playbook file, it replaces this one clause by clause; anything it does not cover falls back to this file. Positions are a generic baseline for a customer-side review of a supplier paper, not legal advice. Every value in "Walk-away" is a default and must be confirmed with counsel for the deal.

| Topic (id) | Standard (accept) | Fallback (acceptable if pushed) | Walk-away (escalate) |
|---|---|---|---|
| Liability (LIAB) | Mutual cap at 12 months of fees paid or payable; mutual exclusion of indirect loss | Cap at 24 months for data or confidentiality breach (super-cap) | No cap on our side; cap below 6 months of fees; one-way exclusions |
| Indemnity (INDM) | Mutual, fault-based, third-party claims only; notice plus control of defence | Supplier-only indemnity for IP infringement and data breach | Broad one-way indemnity; covers the other side's own negligence |
| Term (TERM) | Fixed term; renewal by written agreement | Auto-renewal with notice window up to 60 days and price cap of CPI or 5% | Auto-renewal with notice window over 60 days or uncapped uplift |
| Termination (TERM) | Either party for uncured material breach after 30 days; customer for insolvency | Supplier immediate termination only for non-payment after 14 days warning | One-sided immediate termination for any reason |
| Data protection (DATA) | Processor terms (data processing addendum): purpose limited, sub-processor list, deletion on exit, breach notice within 72 hours | Breach notice within 5 business days | Own-purpose use of our data; unrestricted transfers; no breach duty; no data protection clause at all |
| IP (IPR) | Each side keeps background IP; customer owns deliverables made for it | Supplier owns deliverables, customer gets perpetual licence to use them | Assignment of our pre-existing IP or data to supplier |
| Confidentiality (CONF) | Mutual, 3 to 5 years, standard exclusions | Perpetual for trade secrets | Absent; one-way against us |
| Payment (PAY) | Net 30 from valid invoice | Net 15 | Net under 15 (net 7, net 10) or payment before delivery without refund right |
| Governing law (GOV) | Our home law, or neutral law with arbitration | Supplier home law if deal value is low | Exclusive forum in a jurisdiction we cannot practically litigate in |
| Warranties (WARR) | Services performed with reasonable skill; conformity to specification | Shorter warranty period | Blanket "as is" disclaimer on core services |
| Assignment (ASGN) | Consent required, or notice on change of control | Free assignment to affiliates | Free assignment to any third party |

## Fallback language

Offer only the wording below, adapted to party names. It is a starting point for counsel, never final text.

- LIAB: "Each party's total aggregate liability arising out of this Agreement shall not exceed the fees paid or payable in the twelve (12) months preceding the claim."
- INDM: "Each party shall indemnify the other against third-party claims to the extent caused by its breach of this Agreement, provided the indemnified party gives prompt notice and allows the indemnifying party to control the defence."
- TERM: "Either party may terminate this Agreement on written notice if the other party materially breaches it and fails to cure within thirty (30) days of notice."
- Renewal: "This Agreement renews only by written agreement of the parties. Any renewal fee increase shall not exceed the lesser of five percent (5%) and CPI."
- DATA: "Supplier shall process personal data only on Customer's documented instructions to provide the services, shall notify Customer of a personal data breach without undue delay and within seventy-two (72) hours, and shall delete or return the data on termination."
- IPR: "Each party retains all rights in its pre-existing materials. Nothing in this Agreement assigns Customer's pre-existing materials or data to Supplier."
- CONF: "Each party shall protect the other's Confidential Information with at least reasonable care for five (5) years after disclosure."
- PAY: "Undisputed invoices are payable within thirty (30) days of receipt."

## Reviewing as the supplier

The table above is customer-side. When the user says they are the supplier, keep the same topics but flip whose exposure counts:

| Topic | Risk for a supplier (rate by the walk-away rules) | Usually fine for a supplier |
|---|---|---|
| LIAB | No cap on the supplier's liability (CRITICAL); cap above 24 months of fees; no exclusion of indirect loss | Cap at or below 12 months of fees; customer-only carve-outs |
| INDM | Broad one-way indemnity from the supplier; indemnity for the customer's own negligence | One-way indemnity from the customer for its content and use |
| TERM | Customer termination for convenience with refund of prepaid fees; no right to suspend for non-payment | Auto-renewal; supplier immediate termination for non-payment |
| DATA | Supplier liable for the customer's lawful instructions; unlimited breach liability | Own-purpose use of aggregated or de-identified data, if lawful and disclosed |
| IPR | Assignment of the supplier's background IP or tools; deliverables owned by customer without carve-out for supplier tools | Customer-owned deliverables with supplier background licence |
| PAY | Net over 60; unlimited payment holds; no late-fee right | Net 15 or shorter |
| CONF, GOV, WARR, ASGN | Absent confidentiality; one-way warranties beyond the specification; assignment restrictions blocking a sale | Home-law forum |

State "reviewed as supplier" in the Summary. The helper patterns and the severity labels in `data/patterns.json` are customer-side leads: re-rate each by this table instead of copying the lead severity, and never report a customer-protective term as a supplier risk.
