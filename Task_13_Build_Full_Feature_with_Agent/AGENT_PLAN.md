# Agent Implementation Plan – Student Resource Finder

## 1. Feature Objective
Build a responsive, beginner-friendly web application that lets students browse, search, and filter fictional study resources by title, keywords, category, and difficulty level using HTML, CSS, JavaScript, and local JSON data (`data/resources.json`).

## 2. User Requirements
1. Display a collection of fictional student learning resources.
2. Search resources by title.
3. Search resources using keywords (matching tags, descriptions, and titles).
4. Filter resources by category.
5. Filter resources by difficulty level.
6. Display clear resource descriptions, category, difficulty, and tags.
7. Provide a **Clear Filters** button that resets search and dropdown filters.
8. Show a friendly empty-state message when no matching resources are found.
9. Make the layout responsive for desktop and mobile screens.
10. Keep all resource data fictional and self-contained locally.

## 3. Implementation Steps
1. Define expected behaviour in `FEATURE_SPECIFICATION.md`.
2. Create `data/resources.json` with 10 fictional student learning resources across distinct categories (`Python`, `Web Development`, `SQL & Databases`, `Git & Workflow`, `Computer Science`) and difficulty levels (`Beginner`, `Intermediate`, `Advanced`).
3. Build semantic HTML structure in `index.html` containing header, search input, category dropdown, difficulty dropdown, clear filters button, live result counter, resource card grid, and friendly empty state.
4. Style the interface in `style.css` using responsive CSS Grid, clean typography, accessible focus states, and mobile breakpoints.
5. Implement `filterResources()` and DOM rendering in `script.js` to load `data/resources.json`, apply combined case-insensitive search + category + difficulty filtering, update result counts, and handle empty results or `Clear Filters`.
6. Verify all 7 test cases from `TEST_CASES.md`, inspect the diff in `DIFF_REVIEW.md`, and write `AI_REVIEW_NOTES.md` and `README.md`.

## 4. Files to Be Created
- `index.html`
- `style.css`
- `script.js`
- `data/resources.json`
- `FEATURE_SPECIFICATION.md`
- `AGENT_PLAN.md`
- `DIFF_REVIEW.md`
- `TEST_CASES.md`
- `AI_REVIEW_NOTES.md`
- `screenshots/README.md`
- `README.md`

## 5. Testing Strategy
- Validate `data/resources.json` parses cleanly as JSON with required fields on every resource.
- Test `filterResources()` across all 7 required scenarios: normal search, no-match search, category filter, difficulty filter, search combined with filters, clear/reset filters, and empty search input.
- Verify HTML/CSS/JS serve cleanly over a local HTTP server (`py -m http.server`) and pass Node.js JS syntax and logic checks.

## 6. Possible Errors and Risks
- **CORS error on `file://` URLs:** Opening `index.html` directly without a local HTTP server can block `fetch("data/resources.json")`. Mitigation: document `py -m http.server 8000` in `README.md` and display a clear hint if `fetch` fails in the browser.
- **Case sensitivity or whitespace bugs:** Searching `" python "` might fail if inputs aren't trimmed and lowercased. Mitigation: trim and lowercase query strings before comparing.
- **Missing keywords field:** Calling `.some()` on `undefined` keywords would crash. Mitigation: safely default `resource.keywords || []`.
