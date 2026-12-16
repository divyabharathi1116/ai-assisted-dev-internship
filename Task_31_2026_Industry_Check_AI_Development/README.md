Researches 5 verified 2026 India software and AI job listings to identify real market skills gaps and test one unfamiliar engineering tool locally.

This project reviews five live India job postings retrieved on `2026-12-16`, ranks the top 10 requested skills, compares them honestly against skills practiced in Tasks 1–30, and includes a small `practical-experiment/` Node test-runner and CI workflow prototype. For the full market report, see [industry-check-2026.md](industry-check-2026.md).

# Task 31 – 2026 Industry Check: AI-Assisted Software Development

## Key Reports & Project Files
- **[industry-check-2026.md](industry-check-2026.md)** – Primary 2026 India job market analysis, verified URLs, top 10 skills table, and honest gap review.
- **[JOB_RESEARCH_NOTES.md](JOB_RESEARCH_NOTES.md)** – Raw notes and verification metadata (`2026-12-16`) for all 5 Greenhouse job listings.
- **[SKILLS_GAP_ANALYSIS.md](SKILLS_GAP_ANALYSIS.md)** – Mapping of practiced internship skills (Tasks 1–30) vs unpracticed industry requirements.
- **[PRACTICAL_TOOL_EXPERIMENT.md](PRACTICAL_TOOL_EXPERIMENT.md)** – Setup notes and a blank 1–2 hour timed learning log for testing Node's built-in test runner & CI workflow config.
- **[NEXT_LEARNING_PLAN.md](NEXT_LEARNING_PLAN.md)** – Focused 4-week study roadmap addressing the top unpracticed skills.
- **[practical-experiment/](practical-experiment/README.md)** – Working Node.js (`v20.18.0`) webhook payload validator and `node --test` suite plus sample GitHub Actions CI YAML.
- **[screenshots/README.md](screenshots/README.md)** – Instructions for capturing real job-board and terminal test screenshots.

## Setup & Test Commands (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_31_2026_Industry_Check_AI_Development\practical-experiment
node --version
node --test
```

## What I Need to Learn Next and Why (3-Line Summary)
1. **CI/CD Pipelines (GitHub Actions) & Docker Containers:** Appeared across most 2026 job listings (4/5 mention CI/CD, 2/5 mention Docker/Kubernetes), yet I have only run tests manually on localhost so far.
2. **Typed API Contracts & JavaScript Test Automation:** Modern AI-native teams rely on fast automated API/schema verification before AI-assisted pull requests merge cleanly.
3. **Cloud Fundamentals (AWS/GCP) & Production Databases:** Moving beyond local SQLite to managed cloud services bridges the gap between student capstones and enterprise engineering roles.

## Design Decisions (Summary)
1. **Verified Public Greenhouse Job APIs over Unverified Job Aggregator Summaries:** Ensures every URL, title, location, and publication date was checked directly against HTTP `200` responses on `2026-12-16`.
2. **Zero-Dependency Node.js `node --test` Practical Experiment over Heavy Framework Install:** Demonstrates automated JavaScript contract testing and CI workflow YAML locally without internet package failures or bloated `node_modules`.

## AI Usage & Verification
- **AI Assistance:** Structured the frequency analysis tables, drafted the gap-mapping checklist, and generated the `practical-experiment/` starter validator and CI YAML.
- **Manual Verification:** Audited each of the 5 India job URLs (all confirmed HTTP `200` and published between `2026-11-23` and `2026-12-11`), removed unpracticed skill claims (like Kubernetes/Java/Terraform), left the human sprint timer blank for honest logging, and ran `node --test`.

## Limitations & Future Improvements
- Sample size is 5 senior-to-mid-level and AI-native roles in India; expanding to 15+ entry-level SWE postings over multiple quarters would give broader fresher benchmarks.
- The CI YAML in `practical-experiment/` is validated conceptually; running it on GitHub Actions happens only after pushing to GitHub.

## What I Learned
- AI coding tools (`AGENTS.md`/Skills, Claude Code, Cursor, GitHub Copilot) now appear directly inside real 2026 engineering job descriptions alongside SQL, APIs, Git, and CI/CD.
- Honest self-assessment matters more than listing buzzwords: separating practiced portfolio skills from unpracticed tools turns a vague wishlist into an actionable learning plan.
