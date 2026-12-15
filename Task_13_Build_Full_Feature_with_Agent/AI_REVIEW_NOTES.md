# AI Review Notes – Working with an AI Coding Agent

## 1. How the Agent Helped
The AI coding agent followed a structured plan (`AGENT_PLAN.md` and `FEATURE_SPECIFICATION.md`) before generating code, created the fictional JSON dataset (`data/resources.json`), scaffolded the HTML/CSS/JavaScript UI, and verified the filtering logic with automated checks.

## 2. What the Agent Generated
- 10 fictional study resources across 5 categories and 3 difficulty levels.
- Responsive UI (`index.html` and `style.css`).
- Search, category, difficulty, clear-filters, and empty-state logic (`script.js`).
- Test cases, diff review, and README documentation.

## 3. What Changes Were Reviewed
- Checked that search matches titles, descriptions, and keywords case-insensitively.
- Checked that category, difficulty, and search combine cleanly using `AND` logic.
- Checked that card rendering uses safe DOM APIs (`createElement` + `textContent`) instead of `innerHTML` string interpolation.

## 4. What Errors Were Corrected
- Added defensive defaults (`(searchQuery || "").trim()`, `Array.isArray(resource.keywords)`) so empty or unexpected fields do not throw runtime `TypeError`s.
- Added a clear local-server error message when `fetch("data/resources.json")` fails over `file://`.

## 5. What I Learned from Using an AI Agent
- Writing `AGENT_PLAN.md` and `FEATURE_SPECIFICATION.md` first prevents missing requirements like the Clear Filters button or responsive layout.
- Keeping business logic (`filterResources()`) separate from DOM manipulation makes AI-generated frontend code easy to test automatically.
