This project compares AI, personal, and peer code reviews across three pull-request review cases.

# Task 18 – Code Review with AI

## Project Overview
An **AI Code Review Practice Portfolio** evaluating **three real, publicly accessible GitHub pull requests** across three core engineering topics: **Input Validation**, **Security & Data Handling**, and **Performance & Maintainability**. For each PR, a personal review was written first, compared against AI review comments (classified as valid, partially valid, false positive, or needs more info), and paired with a blank classmate review template.

## Tools Used
- **GitHub Public Pull Requests** (read-only inspection of actual PR diffs; no changes or comments were submitted upstream)
- **AI Code Reviewer**
- **Markdown Review Templates** (`templates/`)

## How the Review Process Works
1. Inspect the real PR metadata and code diff.
2. Write a personal review *before* looking at AI comments.
3. Record and classify every AI comment (**Valid issue**, **Partially valid**, **False positive / unnecessary suggestion**, or **Needs more information**).
4. Leave a clearly marked blank template for a classmate to complete (no classmate feedback invented).
5. Compare perspectives and record a final conclusion and next-time improvement.

## Three Real Pull Request Review Cases
1. **Review 1 – Input Validation:** [`CBIIT/nci-sip-mcp#1042`](https://github.com/CBIIT/nci-sip-mcp/pull/1042) — *test(validation): consolidate envelope field validation tests* ([review_1_input_validation.md](review_cases/review_1_input_validation.md))
2. **Review 2 – Security and Data Handling:** [`danidee111/Lab07-CloudRun-Service-Deploy-1#1`](https://github.com/danidee111/Lab07-CloudRun-Service-Deploy-1/pull/1) — *fix(security): sanitize SQL query in search_items (CM-0001 / CWE-89)* ([review_2_security.md](review_cases/review_2_security.md))
3. **Review 3 – Performance and Maintainability:** [`Alona-Benediuk/RoamNest#42`](https://github.com/Alona-Benediuk/RoamNest/pull/42) — *Optimize property list query performance* ([review_3_performance.md](review_cases/review_3_performance.md))

## How to Complete the Review Templates
Reusable Markdown templates live inside `templates/`:
- `my_review_template.md`
- `ai_review_template.md`
- `classmate_review_template.md` *(for a peer to fill in without inventing feedback)*
- `review_comparison_template.md`

## Screenshots Instructions
To capture evidence screenshots on Windows:
1. Open each of the three GitHub PR URLs above (the **Files changed** tab) in your browser and press `Win + Shift + S` to capture the real PR diffs.
2. Open `AI_REVIEW_SUMMARY.md` or `REVIEW_COMPARISON.md` side by side in Antigravity / VS Code and capture a screenshot of your completed review documentation.

## What I Learned
- Writing a personal review first exposes AI false positives quickly (such as missing surrounding `try/finally` lines or suggesting `select_related` on a one-to-many Django relation).
- Small, focused PRs paired with automated tests (like `CaptureQueriesContext` in Review 3) are much easier to verify safely.

## What I Would Do Differently Next Time
- Inspect the entire file around large deletions (`-29` lines in Review 1) rather than relying only on the diff hunk, and ask a classmate early so peer feedback is filled in alongside the AI review.

## Honest AI Usage Disclosure
- An AI assistant helped inspect the three real GitHub PR diffs fetched via the public GitHub API, generate simulated AI reviewer comments for classification, and organize the comparison and documentation files. All personal review conclusions were checked against the exact fetched diffs, and all classmate review sections remain blank pending real peer review.
