# Client Delivery Proposal – School Fee & Parent Notice System

## Target Outcomes
- Reduce late fees from **22% to `< 8%`**.
- Deliver **same-day fee receipts** (replacing `3 days/term` of manual receipt writing).
- Reach both smartphone families (UPI URI + WhatsApp/portal notice) and basic-phone families (short SMS + printable paper notice).

## 4-Week Implementation Plan
| Week | Deliverable | Acceptance Output |
| --- | --- | --- |
| **Week 1** | Minimised schema, privacy controls & validated CSV import | Masked contact storage, duplicate check, error log |
| **Week 2** | Dashboard filter (`OVERDUE`/`UNPAID`/`PAID`) + mock UPI generator | Office lookup under 5 seconds |
| **Week 3** | Simulated instant receipt engine + basic-phone SMS / printable slip builder | Same-day receipt flow tested end-to-end |
| **Week 4** | CSV ledger reconciliation export, staff training & privacy review handoff | Admin walkthrough + legal/security sign-off checklist |

## Estimated Budget (INR – Beginner Pilot Estimate)
- Initial 4-week build & pilot setup: **₹40,000** one-time
- Monthly hosting & encrypted backups: **₹1,500 – ₹2,500 / month**
- *Optional post-pilot integrations:* Licensed SMS gateway DLT templates (~₹0.15–₹0.25/SMS) and payment gateway MDR fees quoted directly by provider.

## Three Key Risks & Mitigations
1. **Minors' Data Exposure:** Mitigate via strict data minimisation (masked phone, no Aadhaar/DOB/address stored), HTTPS, and mandatory legal/security review before live launch.
2. **Parents Without Smartphones Excluded:** Mitigate by generating printable paper notices and short basic-phone SMS wording automatically alongside UPI links.
3. **Gateway Settlement Mismatch:** Mitigate by exporting daily CSV ledgers with unique `receipt_no` and transaction references for school accountant reconciliation.
