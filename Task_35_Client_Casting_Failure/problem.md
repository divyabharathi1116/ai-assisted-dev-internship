# Problem Statement – Coimbatore Pump Manufacturer Casting Failures

## Client Situation
A pump manufacturer in **Coimbatore** produces cast-iron agricultural and industrial pumps (`FG200` / `FG220` grey iron). Service teams report recurring **hairline cracks near the pump outlet** after **8 to 10 months** in field operation.

## Quantified Cost & Traceability Gaps
1. **Annual Warranty Replacement Cost (`₹6,00,000 / year`):**
   - `₹6,00,000 / 12 = ₹50,000 average per month`.
   - *(Note: Dividing the annual total by 12 gives an arithmetic monthly average only—it is not proof that every individual month experiences an identical ₹50,000 loss, since farm/monsoon pump demand is seasonal.)*
2. **Missing Heat-to-Claim Traceability:** Returned warranty pumps are logged in paper registers without linking `claim_code` back to foundry `heat_number`, `pattern_code`, and `pouring_date`.
3. **Existing Pattern & Fixture Constraints:** The factory already owns expensive wooden/metal foundry patterns and CNC machining fixtures; discarding or replacing every pattern at once is cost-prohibitive, so engineers need pattern-wise defect counts first to target specific core-box/fillet modifications.

## Proposed Client Targets
- Proposed outcome targets: **0 outlet cracks during a 12-month field trial** and **70% warranty cost reduction**.
- *(Important Timeline Note: The 4-week software build enables traceability immediately, whereas proving **0 cracks over a 12-month field trial** requires a full year of post-modification pump operation.)*
