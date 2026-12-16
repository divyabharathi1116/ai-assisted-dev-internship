# Proposed Team AI Coding Policy

**Document Status:** Proposed Team Policy — **Pending Team Review & Approval** (Not an officially approved company policy)  
**Version:** `0.1-draft`  
**Draft Date:** December 16, 2026  
**Proposed Owner Role:** Engineering Lead / Security & Quality Reviewer  
**Review Frequency:** Quarterly (every 3 months) or upon major tool/regulatory changes

---

## 1. Purpose and Scope
- **Why the team uses AI coding tools:** To speed up scaffolding, test creation, documentation, and bug investigation while keeping software reliable and secure.
- **Who must follow this policy:** All developers, interns, reviewers, and contributors working on team repositories.
- **Covered activities:** Code generation, autocomplete, refactoring, unit/integration testing, SQL/query writing, debugging, and technical documentation.

## 2. Approved AI Tools
Only tools reviewed and approved by the team/organization may be used on team projects, and developers must configure each tool's current privacy and data-retention settings before opening project code. See [APPROVED_AI_TOOLS.md](APPROVED_AI_TOOLS.md) for the **proposed reviewable list** (GitHub Copilot, ChatGPT, Google Gemini, Cursor, Antigravity IDE).

## 3. AI Usage Rules
- AI may assist with explanations, code generation, testing, debugging, and documentation.
- **Human accountability:** The developer who commits or opens a pull request is 100% responsible for every submitted line.
- Developers must read, understand, and verify all AI-generated code—never blindly accept suggestions.
- Disclose significant AI assistance using `AI_USAGE_DISCLOSURE_TEMPLATE.md`.

## 4. Code Review Rules
- Every meaningful AI-assisted change must be reviewed before merging (`CODE_REVIEW_CHECKLIST.md`).
- Run automated tests before opening or merging a PR.
- Verify edge cases, error handling, readability, maintainability, new dependencies, and security risks.
- Never merge code simply because an AI assistant claimed it works.

## 5. Security Rules
- **Never** paste passwords, API keys, private tokens, `.env` contents, or customer/personal data into AI prompts.
- Do not upload confidential source code or proprietary business data to unapproved consumer tools.
- Manually audit AI-generated authentication, authorization, session, and CSRF logic.
- Always use parameterized SQL queries (`?` / bound parameters) and validate all user input server-side (`SECURITY_CHECKLIST.md`).

## 6. Secrets Management
- Store secrets in environment variables or approved secret managers—never hardcode secrets in source files, docs, or screenshots.
- Use `.env` strictly for local development and always list `.env` in `.gitignore`.
- Commit `.env.example` with **placeholder values only**.
- Rotate any accidentally exposed key or credential immediately and file an incident report.

## 7. Licence and Copyright Rules
- Never assume AI-generated code is automatically free of copyright or licence obligations (`LICENCE_AND_ATTRIBUTION_RULES.md`).
- Check public-code matching filters, verify the source project's licence (`MIT`, `Apache 2.0`, `GPL`, etc.), preserve required copyright/`NOTICE` attributions, and escalate uncertain cases before merging.

## 8. AI Attribution
Disclose meaningful AI assistance consistently in:
- Pull request descriptions (`AI_USAGE_DISCLOSURE_TEMPLATE.md`).
- Commit descriptions when AI substantially generated or refactored a module.
- Project documentation (`README.md` / `AI_USAGE_LOG.md`) and internal review records.

## 9. Testing Requirements
Before merging AI-assisted code, run applicable checks:
- Unit tests (`pytest` / `unittest`)
- Integration tests (routes, database, mocked external APIs)
- Regression tests when refactoring or modernising legacy modules
- Manual verification of edge cases and error messages
- Security checks (parameterized SQL, hashing, secret scan)
- Accessibility checks (Lighthouse / keyboard testing) for frontend UI changes

## 10. Incident Handling
If a secret is exposed, AI introduces insecure code, a licence violation is discovered, or AI-generated code causes a production issue:
1. Contain immediately (revoke/rotate secret, revert PR, or disable affected endpoint).
2. Document the event using [INCIDENT_REPORT_TEMPLATE.md](INCIDENT_REPORT_TEMPLATE.md) (Timeline, Impact, Root Cause, Fix, Prevention).
3. Review lessons learned with the team and update checklists if needed.

## 11. Developer Responsibilities
- **Developers:** Follow approved-tool settings, test and understand all AI code, protect secrets, and disclose AI usage honestly.
- **Reviewers:** Verify logic, edge cases, tests, security, and licence compliance rather than rubber-stamping AI diffs.
- **Team Leads:** Maintain the approved tool list, enforce branch protection and CI checks, and coordinate quarterly policy reviews.

## 12. Policy Review Metadata
- **Version:** `0.1-draft`
- **Date:** December 16, 2026
- **Proposed Owner Role:** Engineering Lead *(no individual named prior to team approval)*
- **Review Frequency:** Quarterly
- **Approval Status:** **Proposed – Pending Team & Developer Review**
