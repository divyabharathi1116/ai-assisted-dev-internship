# Design Decisions – Task 32

## Decision 1: Batch CSV Import with Row-Level Error Reporting vs All-or-Nothing Reject
- **Choice:** Valid rows insert cleanly while invalid rows (bad date, empty field, unknown store) return line-specific error messages and duplicates are skipped safely.
- **Alternative:** Reject the entire CSV upload if a single row fails.
- **Trade-off:** Staff get immediate progress importing clean billing exports while seeing exactly which lines need correction in Excel, at the cost of handling partial-import state carefully via duplicate guards.

## Decision 2: Mock WhatsApp Preview + Manual Cold-Chain Logger vs Immediate Paid API & IoT Integration
- **Choice:** Build the notification template preview and `2–8 °C` alert rule engine in Python first.
- **Alternative:** Integrate paid WhatsApp BSP webhooks and custom hardware drivers in Week 1.
- **Trade-off:** Delivers working expiry visibility and alert workflows inside the 4-week budget with zero external credentials required during internship evaluation, while leaving clean hooks to connect real APIs later.
