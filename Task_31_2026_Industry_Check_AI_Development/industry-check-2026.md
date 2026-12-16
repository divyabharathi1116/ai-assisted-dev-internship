# 2026 Industry Check: AI-Assisted Software Development (India Market)

- **Research Date:** `2026-12-16`
- **Verification Method:** Live lookup against public Greenhouse job boards + HTTP `200` status verification within the 30-day window (`2026-11-16` to `2026-12-16`).

## 1. Five Verified 2026 India Software & AI Job Listings

| # | Company | Role Title | Location | First Published | Required Experience | Key Skills Requested | Verified URL |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GitLab | Enterprise Applications Developer, Enterprise AI | Bangalore, India | `2026-11-23` | Not specified as fixed years (AI-native full-stack) | AI coding tools, `AGENTS.md` / Skills, Full-stack, SQL, Data modeling, REST APIs, Webhooks, CI/CD, GitLab, Snowflake | https://job-boards.greenhouse.io/gitlab/jobs/8940982002 |
| 2 | Anthropic | Applied AI Architect, Cybersecurity | Bangalore, India | `2026-12-11` | `10+ years` security | Python, LLMs (Claude) for code review/vuln discovery, AppSec/SDLC, Pentesting, CI/CD, Cloud, Threat intelligence | https://job-boards.greenhouse.io/anthropic/jobs/5507935008 |
| 3 | MongoDB | Application engineer | Bengaluru (listing notes Gurugram hybrid in description) | `2026-12-10` | `4–7 years` | Java, SQL/Relational DBs, MongoDB, Python, Git, CI/CD, Docker, Kubernetes, GenAI tools & APIs (OpenAI GPT), AWS/Azure/GCP | https://www.mongodb.com/careers/job/?gh_jid=8333589 |
| 4 | Enterpret | GTM Engineer, Growth | Bengaluru | `2026-11-24` | Production shipped code & LLM agents (years not fixed) | Claude Code, Cursor, LLM-powered agents, Scripting/APIs/Integrations, Salesforce, n8n, Clay | https://job-boards.greenhouse.io/enterpret/jobs/8215306003 |
| 5 | Twilio | Senior Manager, Software Engineering (L5) | Bengaluru, India | `2026-12-01` | `15+ years` (`5+ years` management) | GitHub Copilot, Claude/LLMs, AWS (Lambda, EKS, DynamoDB, Kafka), Kubernetes, Terraform, Microservices, Distributed Systems | https://job-boards.greenhouse.io/twilio/jobs/8406767 |

## 2. Top 10 Requested Skills (Frequency Across the 5 Listings)

| Rank | Skill / Capability | Count (out of 5) | Appearing In | Practiced in Tasks 1–30? |
| --- | --- | --- | --- | --- |
| 1 | AI Coding Tools & LLM Workflows (`AGENTS.md`, Claude Code, Cursor, Copilot, GenAI APIs) | 5 / 5 | GitLab, Anthropic, MongoDB, Enterpret, Twilio | **Yes** (Tasks 1–30, `AGENTS.md` in Task 19, Skills/workflows) |
| 2 | CI/CD Pipelines & SDLC Automation | 3 / 5 | GitLab, Anthropic, MongoDB | **Gap – Not yet practiced** |
| 3 | REST APIs, Webhooks & Integrations | 3 / 5 | GitLab, MongoDB (apps), Enterpret | **Yes** (Tasks 21, 29, 30) |
| 4 | Cloud Platforms (AWS / Azure / GCP) | 3 / 5 | Anthropic, MongoDB, Twilio | **Gap – Not yet practiced** |
| 5 | SQL & Relational / Cloud Databases | 2 / 5 | GitLab, MongoDB (plus DynamoDB in Twilio) | **Yes – SQLite/SQL basics** (Tasks 11, 14, 15, 23, 30); Snowflake/DynamoDB unpracticed |
| 6 | Python Programming | 2 / 5 | Anthropic, MongoDB | **Yes** (Tasks 1–30) |
| 7 | Docker & Kubernetes Containers | 2 / 5 | MongoDB, Twilio (EKS/K8s) | **Gap – Not yet practiced** |
| 8 | Application Security / Secure Code Review | 2 / 5 | Anthropic, Twilio/MongoDB SDLC context | **Partial** (SQLi/hashing basics in Tasks 11, 18, 23; not pentesting) |
| 9 | Git Version Control & Automated Testing | 2 / 5 | MongoDB, GitLab | **Yes** (Git + `unittest`/`pytest`) |
| 10 | Infrastructure as Code / NoSQL / Enterprise Stacks (Java, Terraform, MongoDB) | 2 / 5 | MongoDB, Twilio | **Gap – Not yet practiced** |

## 3. Honest Self-Assessment: Practiced vs. Unpracticed
- **Already Practiced in Internship (Tasks 1–30):** Python fundamentals, Flask web APIs, SQLite & parameterized SQL queries, HTML/CSS/JS, `unittest`/`pytest`, Git & GitHub PR/commit workflows, `AGENTS.md` project rules, and AI-assisted code review.
- **Confirmed Gaps (Do NOT claim mastery yet):** CI/CD pipelines (GitHub Actions / GitLab CI), Docker containers & Kubernetes, AWS/GCP/Azure deployment, Terraform, Java, Snowflake, and production penetration testing.

## 4. Practical Experiment Findings
To bridge one immediate high-frequency gap (**automated CI checks & REST/webhook payload contract validation**), see `practical-experiment/`:
- Built a deterministic JavaScript webhook/API validator (`validator.js`), a `node --test` verification suite (`validator.test.js`), and a starter GitHub Actions workflow (`ci-workflow-sample.yml`).
- Recorded real local test execution in [PRACTICAL_TOOL_EXPERIMENT.md](PRACTICAL_TOOL_EXPERIMENT.md), while leaving the 1–2 hour human sprint timer blank for honest self-timing.
