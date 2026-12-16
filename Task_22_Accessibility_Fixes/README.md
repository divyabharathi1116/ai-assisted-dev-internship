This project audits and improves a student registration page using AI feedback and accessibility testing tools.

# Accessible Student Registration Page

## Project Overview
A responsive HTML5, CSS3, and JavaScript student course registration page audited for accessibility using AI review feedback, then updated with semantic HTML, proper form labels, high-contrast colors, visible keyboard focus rings, and accessible validation feedback.

## Initial Accessibility Issues Audited
The initial audit targeted seven common beginner issues:
- Missing `<label>` associations (placeholder-only inputs)
- Insufficient text contrast
- Missing `alt` / accessible titles on graphics
- Skipped heading levels (`<h1>` → `<h4>`)
- Keyboard navigation barriers and missing `:focus-visible` outlines
- Buttons without clear accessible names
- Redundant ARIA suggestion (`role="main"` on `<main>`, recorded as a false alarm)

## How to Run the Page
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_22_Accessibility_Fixes
py -m http.server 8001
```
Open `http://localhost:8001` in Google Chrome or Edge.

### Verify JavaScript Validation Logic
```powershell
node --check script.js
```

## How to Run Lighthouse & axe
- **Lighthouse (recommended):** Open Chrome DevTools (`F12`) → **Lighthouse** → check **Accessibility** → **Analyze page load**, then record your real score in [LIGHTHOUSE_RESULTS.md](LIGHTHOUSE_RESULTS.md).
- **axe DevTools (optional):** If installed in Chrome/Edge, open DevTools → **axe DevTools** → **Scan ALL of my page**, and record results in [AXE_RESULTS.md](AXE_RESULTS.md).

## Verified Accessibility Fixes & Audit Status
- **Code & JS Validation Verified:** `index.html`, `style.css`, and `script.js` implement all fixes documented in [ACCESSIBILITY_FIXES.md](ACCESSIBILITY_FIXES.md), and `validateRegistrationForm()` passed Node.js validation checks.
- **Actual Lighthouse / axe Browser Scores:** **Pending manual browser run** (no scores were fabricated from the terminal).
- **False Alarms & Unverified Findings:** Documented transparently in [AI_VS_TOOL_COMPARISON.md](AI_VS_TOOL_COMPARISON.md).

## Screenshot Instructions
See [screenshots/README.md](screenshots/README.md) for capturing real Lighthouse report and keyboard-focus screenshots.

## What I Learned
- Native HTML controls and `<label for="...">` solve most accessibility issues cleanly without excessive ARIA.
- Testing keyboard navigation and moving focus to the first invalid form field improves usability for keyboard and screen-reader users alike.

## What I Would Improve Next Time
- Run automated `axe-core` / Playwright accessibility tests in CI alongside manual Lighthouse and screen-reader (NVDA) testing.

## AI Usage Disclosure
- AI assisted in auditing the initial design, generating the improved HTML/CSS/JS, and structuring the review reports; JavaScript syntax and form validation were checked with Node.js, while browser Lighthouse/axe scans remain pending manual execution.
