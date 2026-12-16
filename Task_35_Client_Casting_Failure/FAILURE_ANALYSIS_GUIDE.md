# Failure Analysis Guide & Safety Disclaimer (`FAILURE_ANALYSIS_GUIDE.md`)

## 1. Engineering Non-Certification Disclaimer
This application is strictly a **traceability and warranty data logger**. It **does NOT evaluate, simulate, or certify** structural integrity, hydraulic pressure limits, metallurgy, or workplace pump safety. Qualified mechanical/foundry engineers must verify all corrective actions through physical testing (e.g., hydrostatic burst tests, dye-penetrant inspection, and microstructure checks).

## 2. Pattern & Fixture Constraint Workflow
Because existing Coimbatore foundry patterns and CNC fixtures represent sunk capital:
1. Track every crack claim against exact `heat_number` and `pattern_code`.
2. Watch for `8.0–10.0` month `Outlet Flange` fatigue clusters on specific patterns (e.g., `PAT-OUT-A1`) rather than guessing across all pump models.
3. Combine software pattern counts with physical riser/gating checks, wall-thickness ultrasound measurements, and flange bolt torque audits before modifying expensive fixtures.

## 3. Safe Image Upload Rules (`claim_service.py`)
1. Allow only `.png`, `.jpg`, and `.jpeg` extensions (never `.html`, `.svg`, or `.exe`).
2. Verify actual file magic bytes (`\x89PNG\r\n\x1a\n` for PNG, `\xff\xd8\xff` for JPEG).
3. Enforce maximum payload size (`<= 2 MB`).
4. Ignore user-supplied path characters and save under a generated `uuid4().hex` filename inside `uploads/`.
