# AI Usage & Verification – Task 35

## AI Assistance
- Helped structure SQLite tables, magic-byte file verification helpers, and Flask templates.

## Manual Verification
- Checked arithmetic framing: `₹6,00,000 / 12 = ₹50,000 average/month` explicitly noted as an average across 12 months rather than uniform monthly losses.
- Checked wording across `problem.md`, `proposal.md`, and `FAILURE_ANALYSIS_GUIDE.md` so no unverified structural safety claims are made and 12-month field validation is distinguished from the 4-week software build.
- Verified with `pytest` (`3 passed in 0.26s`) that `.exe`, `.html`, fake PNG headers, and `> 2 MB` uploads raise errors/HTTP `400` while real JPEG/PNG headers succeed.
