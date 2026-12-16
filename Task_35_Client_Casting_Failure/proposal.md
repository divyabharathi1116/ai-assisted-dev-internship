# Client Delivery Proposal – Casting Failure & Warranty Tracker

## Proposed Targets & Scope Boundary
- Deliver heat-to-claim software traceability in **4 weeks**.
- Support the factory's engineering investigation toward **proposed targets** of **0 outlet cracks in a 12-month field trial** and **70% warranty cost reduction** (recognizing that the 12-month physical durability trial extends beyond the 4-week software build).

## 4-Week Software Implementation Plan
| Week | Deliverable | Acceptance Output |
| --- | --- | --- |
| **Week 1** | Foundry heat/batch + pattern schema | Duplicate-safe `heat_number` and `pattern_code` registration |
| **Week 2** | Field claim logging + zone/status filtering | Filter claims by `Outlet Flange` vs other zones |
| **Week 3** | Safe defect photo upload (`PNG`/`JPG`, magic-byte & `<= 2 MB` check) | Spoofed/oversized files blocked cleanly with HTTP `400` |
| **Week 4** | Weekly pattern/8–10 month outlet cluster summary & QA training | Pattern-wise claim breakdown verified by plant QA engineer |

## Estimated Budget (INR – Beginner Pilot Estimate)
- Initial 4-week software build & factory setup: **₹45,000** one-time
- Monthly local/cloud server & photo storage backup: **₹1,500 – ₹2,500 / month**
- *Note on Tooling Costs:* Physical metallurgical lab tests, non-destructive dye-penetrant kits, and CNC/pattern modifications are engineering capital costs outside software scope.

## Three Key Risks & Mitigations
1. **Incompatible Existing Patterns/Fixtures:** Modifying patterns requires capital approval; mitigate by grouping warranty costs per `pattern_code` first so engineers fix only high-failure patterns/fillets rather than scrapping all tooling.
2. **Malicious or Corrupted Image Uploads from Field Technicians:** Mitigate using strict extension whitelist, magic-byte inspection, `2 MB` size cap, and UUID filename renaming (`validate_and_save_claim_image`).
3. **Treating Software Logs as Structural Proof:** Mitigate via clear documentation and UI disclaimers stating that physical pressure testing and metallurgical inspection—not this web tracker—verify casting safety.
