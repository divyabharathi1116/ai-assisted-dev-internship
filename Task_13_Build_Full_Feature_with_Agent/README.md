Done: Built a student resource search and filter application using an AI coding agent, reviewed the implementation and tested its features.

# Student Resource Finder – Search and Filter Application

## Overview
A responsive HTML, CSS, and JavaScript web application that helps students search and filter fictional learning resources by title, keywords, category, and difficulty level using local JSON data (`data/resources.json`).

## Features
- Displays 10 fictional student learning resources with title, category, difficulty badge, description, and keyword tags.
- Instant search across titles, descriptions, and keywords.
- Category dropdown filter (populated dynamically from `data/resources.json`).
- Difficulty level filter (`Beginner`, `Intermediate`, `Advanced`).
- **Clear Filters** button to reset search and dropdowns in one click.
- Friendly empty-state message when no resources match.
- Responsive layout for desktop, tablet, and mobile screens.

## Installation & Execution Instructions
Because browsers restrict `fetch("data/resources.json")` on `file://` URLs, serve the folder with a lightweight local HTTP server:

1. Open PowerShell inside `Task_13_Build_Full_Feature_with_Agent`:
   ```powershell
   cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_13_Build_Full_Feature_with_Agent
   ```
2. Start Python's built-in HTTP server:
   ```powershell
   py -m http.server 8000
   ```
3. Open your browser and visit `http://localhost:8000`.

### Optional Logic Check (Node.js)
```powershell
node --check script.js
```

## Screenshots
See [screenshots/README.md](screenshots/README.md) for instructions on capturing and saving real browser screenshots of the running application.

## What I Learned
- **Plan before coding:** Creating `AGENT_PLAN.md` and `FEATURE_SPECIFICATION.md` upfront gave the agent clear acceptance criteria.
- **Test pure logic separately:** Keeping `filterResources()` separate from DOM rendering allowed automated testing of all 7 search and filter scenarios.
- **Always review diffs:** Reviewing `DIFF_REVIEW.md` caught potential `file://` CORS issues and missing array guards before finishing.

## What I Would Improve Next Time
- Add keyboard shortcuts (such as pressing `/` to focus search and `Esc` to clear filters).
- Add automated browser end-to-end UI tests (e.g., Playwright) alongside the Node.js unit checks.
- Highlight the matching search text inside each visible resource card.
