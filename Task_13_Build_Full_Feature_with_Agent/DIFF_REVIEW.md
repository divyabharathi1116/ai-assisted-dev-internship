# Diff Review – Student Resource Finder

## 1. Files Created / Changed
Inside `Task_13_Build_Full_Feature_with_Agent/`:
- `AGENT_PLAN.md`
- `FEATURE_SPECIFICATION.md`
- `data/resources.json`
- `index.html`
- `style.css`
- `script.js`
- `TEST_CASES.md`
- `AI_REVIEW_NOTES.md`
- `DIFF_REVIEW.md`
- `screenshots/README.md`
- `README.md`

## 2. What the AI Agent Implemented
- Built a semantic HTML page (`index.html`) with search input, Category and Difficulty dropdowns, a Clear Filters button, a live count bar, card grid, and an empty-state container.
- Created a responsive CSS Grid layout (`style.css`) that stacks controls cleanly on mobile viewports (`max-width: 780px`).
- Implemented pure filtering (`filterResources()`), category dropdown population, DOM card rendering (using `textContent` rather than `innerHTML` for user/JSON text), and `fetch("data/resources.json")` loading in `script.js`.

## 3. Important Code Changes Made During Review
1. **DOM XSS safety:** Verified `renderResources()` uses `document.createElement()` and `.textContent` instead of building HTML strings with `innerHTML`.
2. **Pure function separation:** Extracted `filterResources()` from DOM listeners so filtering can be tested directly in Node.js as well as in the browser.
3. **Whitespace handling:** Added `.trim()` on `searchQuery` so typing spaces does not hide all results.

## 4. Problems Identified & Corrections Made
- **Problem:** Opening `index.html` over `file://` can block `fetch("data/resources.json")` due to browser CORS rules.
- **Correction:** Added a clear `.catch()` error message in `script.js` instructing the user to run `py -m http.server 8000`, and documented local server startup in `README.md`.
- **Problem:** `keywords` could be missing on an item if JSON is edited later.
- **Correction:** Added `Array.isArray(resource.keywords) ? resource.keywords : []` guard in `filterResources()`.

## 5. Final Review Result
**Approved.** All 11 required files are present, `script.js` passes `node --check`, and all 7 functional filter/search tests pass.
