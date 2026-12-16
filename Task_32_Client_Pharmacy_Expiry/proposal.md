# Client Delivery Proposal – Pharmacy Expiry & Cold-Chain Tracker

## Objective
Deliver an intuitive web dashboard across all 5 stores to surface expiring batches early, enable inter-store transfers, and log `2–8 °C` cold-chain checks—targeting a **50% reduction in monthly expiry loss (`₹1,20,000` down to `₹60,000/month`) within 3 months**.

## 4-Week Implementation Plan
| Week | Deliverable | Acceptance Output |
| --- | --- | --- |
| **Week 1** | Database schema + CSV import with validation | Clean import skipping duplicates & rejecting malformed dates/fields |
| **Week 2** | Multi-store expiry dashboard (`30/60/90` day buckets) + simulated `2–8 °C` logger | Live store filter & out-of-range temp alerts |
| **Week 3** | Inter-store stock transfer module + mock WhatsApp alert preview | Atomic quantity move + transfer audit trail |
| **Week 4** | Weekly summary report, user training & live billing POS export check | Branch manager walkthrough + 3-month baseline snapshot |

## Estimated Budget (INR – Beginner / Freelance Pilot Estimate)
- Initial 4-week custom build & setup (5 stores): **₹45,000** one-time
- Monthly lightweight cloud hosting & database backup: **₹1,500 – ₹2,500 / month**
- *Optional later phase:* IoT USB/Wi-Fi fridge sensor hardware (~₹3,500–₹6,000 per fridge) and WhatsApp Business API template fees (~₹0.80/alert) quoted separately if the pharmacy upgrades beyond manual logs.

## Three Key Risks & Mitigations
1. **Staff skip daily CSV uploads:** Mitigate by exporting directly from existing billing software once every evening in `< 2 minutes`.
2. **Inaccurate batch dates in legacy spreadsheets:** Mitigate with strict CSV date (`YYYY-MM-DD`) and quantity validation that flags bad rows instead of silently importing garbage.
3. **Delayed inter-branch physical delivery:** Mitigate by highlighting `31–60` day warning batches early alongside weekly manager transfer reviews.

## How We Measure the 3-Month 50% Reduction Target
- Compare trailing 3-month baseline (`₹1,20,000/month` average written-off expired stock value) against monthly closed-out write-offs in Months 1, 2, and 3 post-launch, while separately tracking INR value of transferred batches sold before expiry.
