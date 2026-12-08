# AI-Assisted Development Tools — Internship Comparison Guide

![Internship Project](https://img.shields.io/badge/Project-Internship%20Assignment-blue)
![Tools Compared](https://img.shields.io/badge/Tools%20Compared-5-success)
![Verified Date](https://img.shields.io/badge/Info%20Verified-December%207%2C%202026-informational)
![Markdown](https://img.shields.io/badge/Format-GitHub%20Markdown-lightgrey)

A beginner-friendly, research-backed technical comparison of five major AI-assisted software development tools: **GitHub Copilot**, **Cursor**, **Claude Code**, **OpenAI Codex**, and **Gemini Code Assist** (including its sunset timeline and transition to **Google Antigravity**).

> **Verification Notice:** All product capabilities, pricing tiers, student eligibility rules, lifecycle notices, and privacy policies in this document were verified against official vendor documentation on **December 7, 2026**. Because AI developer tools evolve rapidly, always check the linked official pages before making purchasing or compliance decisions.

---

## Table of Contents

- [1. Introduction](#1-introduction)
- [2. Individual Tool Analysis](#2-individual-tool-analysis)
  - [2.1 GitHub Copilot](#21-github-copilot)
  - [2.2 Cursor](#22-cursor)
  - [2.3 Claude Code](#23-claude-code)
  - [2.4 OpenAI Codex](#24-openai-codex)
  - [2.5 Gemini Code Assist](#25-gemini-code-assist)
- [3. Comparison Table](#3-comparison-table)
- [4. Advantages of AI Coding Assistants](#4-advantages-of-ai-coding-assistants)
- [5. Privacy and Security Best Practices](#5-privacy-and-security-best-practices)
- [6. What I Learned](#6-what-i-learned)
- [7. Conclusion](#7-conclusion)
- [8. Official Documentation](#8-official-documentation)
- [Project Execution and Testing](#project-execution-and-testing)

---

## 1. Introduction

### What Are AI-Assisted Coding Tools?
AI-assisted coding tools are software development assistants powered by large language models (LLMs) that integrate into code editors (IDEs), command-line terminals, and cloud development platforms. Depending on the tool, they can predict the next lines of code as you type, answer programming questions in natural language, explain unfamiliar codebases, write unit tests, and even act as autonomous agents that plan edits, modify multiple files, and run terminal commands.

### Why Do Developers Use AI Coding Assistants?
Developers—from students learning their first language to senior engineers maintaining large production systems—use AI coding assistants to:
- **Reduce boilerplate work:** Speed up repetitive tasks like writing CRUD functions, data models, regex patterns, and test scaffolding.
- **Understand unfamiliar code faster:** Summarize large files, trace bugs, and explain error messages in plain language.
- **Stay in flow:** Minimize context switching between the editor, search engines, and documentation pages.
- **Automate multi-step tasks:** Delegate tasks such as refactoring across files, generating pull request summaries, or running test-fix loops to coding agents.

### Overview of the Five Tools Compared
1. **GitHub Copilot:** GitHub's AI pair programmer and coding agent integrated across major IDEs (VS Code, JetBrains, Visual Studio, Xcode, Neovim), the CLI, and GitHub.com.
2. **Cursor:** An AI-first code editor built as a fork of VS Code, designed around predictive multi-line editing (`Tab`), codebase-aware chat, and autonomous multi-file agents.
3. **Claude Code:** Anthropic's agentic coding tool built for the terminal (CLI), IDE extensions (VS Code and JetBrains), desktop, and web, focused on codebase reasoning, command execution, and Git workflows.
4. **OpenAI Codex:** OpenAI's agentic software engineering workspace integrated across ChatGPT subscriptions, the open-source Codex CLI, IDE extensions, and Codex Cloud.
5. **Gemini Code Assist:** Google Cloud's AI coding assistant for IDEs and Google Cloud services. **Important lifecycle update:** Google shut down its free/individual tier in June 2026 and ended new sales of standalone Standard and Enterprise editions in October 2026, transitioning its coding roadmap to **Google Antigravity** and **Gemini Enterprise**.

---

## 2. Individual Tool Analysis

### 2.1 GitHub Copilot

#### A. How It Works
- **Autocomplete:** Copilot provides real-time inline suggestions ("ghost text") and next-edit suggestions directly inside supported IDEs (VS Code, Visual Studio, JetBrains IDEs, Neovim, Xcode). As you type, it reads the surrounding code, open tabs, and comments, allowing you to accept suggestions with `Tab`.
- **Chat:** Copilot Chat runs in an IDE sidebar, inline editor prompt, and on GitHub.com. Developers can ask programming questions, request bug explanations, generate unit tests, or reference workspace files and terminal errors.
- **Agent:** Copilot supports local Agent Mode in IDEs, Copilot CLI, and cloud coding agents. In agent workflows, Copilot can plan multi-step changes, edit multiple files, run terminal commands, assist with code reviews, and open or update pull requests. Advanced chat, model selection, and agent operations consume monthly **GitHub AI Credits** based on token usage.

#### B. Student Pricing
- **Ordinary Free Plan:** Yes — **Copilot Free** (`$0/month`) is available to any signed-in GitHub user. It uses auto model selection and is capped at **2,000 code completions per month** and **50 chat/agent requests per month**.
- **Special Student Plan / Discount:** Yes — **Copilot Student** (`$0`) is a dedicated free benefit distinct from Copilot Free. Unlike the ordinary Free plan, Copilot Student provides **unlimited code completions** alongside an allowance of AI credits for chat and agent workflows (using auto model selection).
- **Student Verification Requirements:** Available to verified students aged **13 or older** enrolled in a degree- or diploma-granting course of study. Students must apply through **GitHub Education** (`github.com/settings/education/benefits`) with valid proof of academic enrollment, then activate the Copilot Student benefit in account settings. Eligibility is periodically re-evaluated.
- **Paid Plan Options:**
  - **Copilot Pro:** `$10 USD/month` (unlimited code completions, expanded AI credits, model selection, code review, and cloud features).
  - **Copilot Pro+:** `$39 USD/month` (larger monthly AI credit allowance and access to premium models).
  - **Copilot Max:** `$100 USD/month` (highest individual AI credit tier for heavy agent workloads).
  - **Copilot Business:** `$19 USD/user/month` (centralized management, policy controls, audit logs, IP protections).
  - **Copilot Enterprise:** `$39 USD/user/month` (higher pooled credits, deep codebase indexing, and enterprise governance).
- **Regional Availability & Usage Limitations:** Available globally wherever GitHub services are accessible, though specific third-party model availability and regional routing can vary. Self-hosted GitHub Enterprise Server instances do not support Copilot directly. Free and Student plans are limited to auto model selection and monthly AI credit quotas, and certain resource-heavy features are restricted on Student accounts.

#### C. Privacy Settings
- **Source Code Handling:** Snippets, open file context, prompts, and suggestions are sent encrypted over the network to generate completions and chat/agent responses. GitHub also offers a public-code duplication filter to avoid matching public repositories.
- **AI Model Training:**
  - **Business & Enterprise plans:** GitHub contractually commits that customer prompts, suggestions, and code are **never used** to train foundational AI models.
  - **Individual plans (Free, Pro, Pro+, Max):** Interaction data (prompts, code snippets, accepted/modified suggestions) may be used by GitHub to train and improve models **unless the user opts out**. (Under GitHub's terms, Copilot Student accounts also receive specific exemptions from individual training policies—verify your current toggle in Copilot settings).
- **Available Privacy Controls:**
  - Personal toggle in GitHub Copilot settings to disable *"Allow GitHub to use my data for AI model training"*.
  - **Content Exclusion** rules for organization-owned repositories to hide specific files or directories from Copilot.
  - Zero Data Retention (ZDR) agreements with certain third-party model providers depending on the selected model.
- **Protecting Confidential Code:** Opt out of data training in account settings, avoid pasting secrets into prompts, use `.gitignore` / Content Exclusion rules where supported, and keep in mind that GitHub documents Content Exclusion as a guardrail for supported tools rather than an absolute filesystem security boundary (for example, external MCP servers or IDE type metadata can still surface context).

---

### 2.2 Cursor

#### A. How It Works
- **Autocomplete:** Cursor replaces standard autocomplete with **Cursor Tab**, a predictive editing model that anticipates your next code change—including multi-line edits, missing imports, and jump-to-next-edit updates across files. Press `Tab` to accept full suggestions or `Ctrl + →` (`⌘ + →` on macOS) to accept word-by-word.
- **Chat:** Cursor includes an integrated Chat sidebar (`Ctrl/⌘ + L`) and Inline Edit (`Ctrl/⌘ + K`). Because Cursor indexes your local repository, Chat can answer questions about your entire project and reference specific files, symbols, or documentation.
- **Agent:** Cursor's Agent (formerly Composer/Agent workflows) can autonomously search the codebase, plan multi-step changes (with **Plan Mode** via `Shift + Tab`), create or edit multiple files, execute terminal commands, use browser tools, and run background **Cloud Agents** inside isolated virtual machines. Automatic checkpoints let developers roll back unwanted edits.

#### B. Student Pricing
- **Ordinary Free Plan:** Yes — **Hobby (`$0/month`)** is available to anyone and includes basic editor access, limited Tab completions, and limited agent/chat requests using default Cursor models.
- **Special Student Plan / Discount:** **No universal global student discount is currently offered.** Cursor's earlier blanket education grant (which previously offered 1 year of Pro via SheerID verification) has concluded. Today, Cursor directs students to:
  - The **Hobby (Free)** tier.
  - **On-campus and online promotional events** listed on `cursor.com/students`, where academic credits or temporary discounts are occasionally distributed.
  - **Cursor Start (India-only regional plan):** Priced at **₹649/month** (tax-inclusive, supporting UPI and cards), specifically designed for builders, developers, and students in India.
- **Student Verification Requirements:** Because there is no standing global student tier, no continuous global student verification flow is active; event-based promos and campus programs specify eligibility per event.
- **Paid Plan Options:**
  - **Cursor Start (India only):** `₹649/month` (native/Cursor models, Composer, cloud agents).
  - **Plus:** `$8/month` (base usage pool for native/bundled models like Grok and Composer).
  - **Premium (formerly Pro tiering):** `$30/month` (4× the usage of Plus, cloud agents, code reviews, and third-party model access billed at API list rates).
  - **Super:** `$100/month` (15× Plus usage pool).
  - **Ultra:** `$200/month` (50× Plus usage pool for heavy agentic workloads).
  - **Teams:** Starts at `$30–$40/user/month` (scaling up to `$100` and `$200/user/month` tiers for larger usage pools), adding centralized billing, SAML/OIDC SSO, and enforced team privacy.
  - **Enterprise:** Custom pricing (pooled usage, audit logs, SCIM, compliance options).
- **Regional Availability & Usage Limitations:** Available globally, with localized pricing and payment methods (such as **Cursor Start** in India). Individual paid plans bundle weekly/monthly usage pools for Cursor's native/bundled models, while frontier third-party models (such as Claude, OpenAI GPT, and Gemini) generally draw against on-demand/API list-price usage limits.

#### C. Privacy Settings
- **Source Code Handling:** Cursor indexes your codebase to supply relevant context to prompts and sends code snippets to Cursor's backend and model providers to generate responses. For **Cloud Agents**, repositories run inside isolated, encrypted virtual machines only for the active task and are deleted immediately afterward.
- **AI Model Training:**
  - **Privacy Mode ON:** Cursor guarantees that your code, prompts, and editor actions are **never stored or used** to train models. Cursor also maintains **Zero Data Retention (ZDR)** agreements with major model providers (such as OpenAI and Anthropic) when Privacy Mode is enabled. *(Note: Model providers may still run automated abuse/safety classifiers, temporarily isolating flagged prompts if a terms-of-service trigger occurs.)*
  - **Privacy Mode OFF:** Cursor may store and use codebase context, prompts, edits, and telemetry to improve its product and train AI models.
- **Available Privacy Controls:**
  - **Privacy Mode** toggle under `Cursor Settings > Privacy` (available even on the Free Hobby tier, and enforceable organization-wide on Teams/Enterprise plans).
  - **`.cursorignore`** file (works like `.gitignore`) to exclude sensitive files or directories from codebase indexing and AI context.
  - **Cloud Agents** run in Privacy Mode by default.
  - Security compliance attestations documented on `trust.cursor.com` (SOC 2 Type II, ISO/IEC 27001:2022, ISO/IEC 42001:2023).
- **Protecting Confidential Code:** Enable **Privacy Mode** immediately after installing Cursor, add `.env`, credential files, and proprietary secrets to `.cursorignore`, and avoid disabling Privacy Mode on private or employer/client projects.

---

### 2.3 Claude Code

#### A. How It Works
- **Autocomplete:** **Not natively supported.** Unlike GitHub Copilot or Cursor, Claude Code is an agent-first coding tool rather than an inline typing assistant. Its official CLI, VS Code extension, and JetBrains plugin do **not** provide low-latency ghost-text (`Tab`) autocomplete while typing. (Developers wanting inline completions typically pair it with another IDE feature or third-party plugin.)
- **Chat:** Claude Code provides an interactive conversational interface in the terminal, desktop app, web, and inside the official VS Code panel or JetBrains plugin wrapper. Developers can ask questions about architecture, debug stack traces, review diffs, and discuss implementation plans.
- **Agent:** Agentic execution is Claude Code's primary design. It reads across entire repositories, plans multi-file edits (rendering editable plans in VS Code), modifies code with visual diff previews, executes shell commands and test suites, manages Git commits and pull requests, and connects to external services (such as GitHub, Jira, or databases) via the **Model Context Protocol (MCP)**.

#### B. Student Pricing
- **Ordinary Free Plan:** **No free access to Claude Code.** While Anthropic offers a `$0` Claude Free plan for standard web/mobile chat, **Claude Code is excluded from the Free plan**.
- **Special Student Plan / Discount:** **No individual student discount** is available on public consumer plans (such as Claude Pro). However, Anthropic offers **Claude for Education**, an institutional program negotiated directly with universities and colleges. If a university deploys Claude for Education, students, faculty, and staff may receive access via institutional Single Sign-On (SSO)—whether Claude Code is enabled depends on the university's workspace configuration.
- **Student Verification Requirements:** No individual student verification portal exists for retail discounts. Institutional access requires an active university email/SSO login at a participating school.
- **Paid Plan Options:**
  - **Claude Pro:** `$20/month` (or `~$17/month` billed annually) — minimum tier that includes Claude Code, sharing rolling 5-hour and weekly usage limits with standard Claude chat.
  - **Claude Max:** `$100/month` — roughly 5× Pro usage capacity plus bundled API developer credits.
  - **Claude Ultra:** `$200/month` — roughly 10× weekly Pro usage and removed 5-hour rate limits for verified accounts.
  - **Team & Enterprise:** Seat-based commercial plans (Team standard seats starting around `$25/month` monthly or `$20/month` annually) with central admin and commercial privacy terms.
  - **Claude Console (API):** Pay-as-you-go token-based billing without a fixed monthly subscription.
- **Regional Availability & Usage Limitations:** Strictly limited to Anthropic's officially supported countries and territories (spanning over 160 countries, including the US, UK, EU, India, Japan, Singapore, Australia, and others; inaccessible from unsupported regions). Consumer tiers enforce shared 5-hour and weekly rate limits across chat and Claude Code sessions.

#### C. Privacy Settings
- **Source Code Handling:** Claude Code reads local files and sends prompts, file excerpts, and tool outputs encrypted in transit and at rest to Anthropic's servers to generate actions. Locally, session transcripts are stored in plaintext under `~/.claude/projects/` for 30 days by default (configurable via `cleanupPeriodDays`).
- **AI Model Training:**
  - **Consumer plans (Pro, Max, Ultra):** If the *"Help improve our AI models"* privacy setting is enabled, Anthropic may use coding sessions and prompts for model training (retained in de-identified form for up to **5 years**). If you **turn this setting off**, Anthropic does not use new or resumed sessions for training, and deleted sessions are purged from backend storage within **30 days**.
  - **Commercial, API, & Education plans (Team, Enterprise, Claude for Education, API Console):** **Anthropic does not train models** on your code or prompts by default.
  - **Explicit feedback caveat:** Transcripts sent manually using `/feedback` or `/bug` commands may be retained for up to **5 years** for product improvement and safety review. Sessions flagged by automated safety classifiers can be retained up to **2 years**.
- **Available Privacy Controls:**
  - Account-level model improvement toggle in `claude.ai` privacy settings (`claude.ai/settings/data-privacy-controls`).
  - Local permission prompts before executing shell commands, file writes, or network actions.
  - `.claude/settings.json` deny-rules to block Claude Code from reading sensitive paths or files.
  - **Zero Data Retention (ZDR)** available by request for eligible Enterprise/API agreements.
- **Protecting Confidential Code:** Turn off model training in your consumer account settings (or use API/Enterprise commercial billing), configure read-deny rules in `.claude/settings.json` so `.env` and secret keys are never read, avoid submitting sensitive code via `/bug` or `/feedback`, and run untrusted agent commands inside sandboxed containers.

---

### 2.4 OpenAI Codex

#### A. How It Works
- **Autocomplete:** **Not natively focused on inline ghost-text autocomplete.** OpenAI's official Codex surfaces (Codex CLI, official IDE extensions for VS Code/JetBrains/Xcode, desktop app, and web) are built around **agentic task execution, chat panels, and multi-file edits** rather than live keystroke-by-keystroke `Tab` completions. (Third-party community extensions exist for autocomplete, but it is not the primary official IDE workflow.)
- **Chat:** Through the ChatGPT interface, desktop app, and Codex IDE extension panel, developers can ask questions about open files, debug code, discuss architecture, and prompt targeted inline or multi-file changes.
- **Agent:** Codex functions as an autonomous software engineering agent across multiple environments:
  - **Codex CLI (`@openai/codex`):** An open-source terminal agent that inspects repositories, edits files, runs tests, and connects to external tools via MCP.
  - **Codex Cloud / Web:** Executes background engineering tasks, bug fixes, and automated pull-request reviews in isolated cloud sandboxes connected to GitHub.

#### B. Student Pricing
- **Ordinary Free Plan:** Yes — **ChatGPT Free (`$0/month`)** provides limited introductory access to light Codex tasks (subject to rollout and strict usage limits).
- **Special Student Plan / Discount:** **No universal individual student discount** is offered on retail Plus/Pro tiers. Instead, OpenAI offers **ChatGPT Edu** (institutional plans deployed through universities and colleges), which includes **Codex** alongside institutional privacy protections and higher message limits. Availability depends on whether your university has an active ChatGPT Edu deployment.
- **Student Verification Requirements:** Retail discounts are not available via self-serve student verification; ChatGPT Edu access is provisioned by participating academic institutions via campus credentials/SSO.
- **Paid Plan Options (Bundled with ChatGPT Plans or API):**
  - **ChatGPT Go:** `$8/month` (lightweight, regular coding tasks).
  - **ChatGPT Plus:** `$20/month` (full multi-surface Codex access across web, CLI, IDE extension, mobile, and automated code reviews).
  - **ChatGPT Pro:** `$100`, `$200`, or `$500/month` tiers (5× to 20×+ higher usage headroom and faster execution).
  - **ChatGPT Business / Enterprise / Edu:** Team and organizational plans (Business starting at `$20/user/month` billed annually) with shared workspaces, admin controls, and commercial data guarantees.
  - **OpenAI API Key:** Pay-as-you-go token pricing (note: API-key mode bypasses cloud-native ChatGPT features like automated GitHub/Slack integrations).
- **Regional Availability & Usage Limitations:** Available across OpenAI's supported countries and territories (`developers.openai.com/api/docs/supported-countries`). Usage allowances for Codex share the underlying rolling limits/credits of your ChatGPT subscription tier; automated safety auto-reviews generally do not count against usage caps.

#### C. Privacy Settings
- **Source Code Handling:** Prompts, selected code snippets, and repository context processed by Codex are encrypted in transit and at rest. In the local **Codex CLI**, the agent runs inside a workspace sandbox with **network access disabled by default**; non-Git folders default to read-only, while Git repositories default to Auto mode with user approval gates.
- **AI Model Training:**
  - **Personal plans (Free, Go, Plus, Pro):** Content and coding interactions **may be used to train OpenAI models by default** unless you opt out.
  - **ChatGPT Business, Enterprise, Edu, and OpenAI API:** OpenAI **does not use** inputs, outputs, or workspace code to train its models by default.
- **Available Privacy Controls:**
  - ChatGPT **Data Controls** toggle (`Settings > Data controls > Improve the model for everyone`) and OpenAI's Privacy Portal (`Do not train on my content`). Turning this off applies to your Codex sessions while keeping history.
  - **Temporary Chats** for isolated sessions.
  - Local CLI sandbox modes, `AGENTS.md` / `config.toml` permissions, and approval prompts.
  - Institutional/enterprise compliance frameworks (including FERPA alignment for ChatGPT Edu, GDPR, and SOC/enterprise controls).
- **Protecting Confidential Code:** Disable *"Improve the model for everyone"* in ChatGPT Data Controls (or use API/Edu/Business accounts), never run the CLI with unsafe permission-bypass flags (such as `--yolo`) on sensitive repositories, keep default network-disabled sandboxing enabled, and avoid pasting API keys into prompts.

---

### 2.5 Gemini Code Assist

> **Important Product Status & Replacement Notice:**
> Google has **discontinued and sunset** standalone **Gemini Code Assist** subscriptions to unify its developer tools into **Google Antigravity** (an agent-first development platform) and **Gemini Enterprise**:
> - **June 18, 2026:** **Gemini Code Assist for individuals** (the free consumer tier) and Gemini CLI access via Google AI Pro/Ultra were **shut down** and stopped serving requests.
> - **October 9, 2026:** Google **ended new sales** of standalone Gemini Code Assist Standard and Enterprise subscriptions. New Gemini Enterprise subscriptions also stopped including legacy Code Assist entitlements.
> - **Transition / Phase-Out Windows for Existing Customers:** Existing annual contracts can auto-renew only through **January 31, 2027** (no new licenses can be added after that date); monthly contracts can auto-renew through **December 31, 2027**; existing Gemini Enterprise bundles retain Code Assist entitlements until **March 31, 2027**. Legacy model support is capped at the Gemini 3.x family.
> - **Replacement:** Google's active replacement is **Google Antigravity** (`antigravity.google`)—comprising the Antigravity IDE/app, VS Code and JetBrains extensions, and Antigravity CLI—alongside **Gemini Enterprise**.

#### A. How It Works
- **Autocomplete:** In supported IDEs (VS Code, JetBrains IDEs, Android Studio, Cloud Workstations/Cloud Shell), Gemini Code Assist provided real-time, context-aware inline code completions as developers typed, as well as natural-language-to-code generation.
- **Chat:** Included an in-IDE conversational chat panel that could explain code blocks, debug errors, generate unit tests, and reason across multi-file local codebases. Integration with Google Cloud services (BigQuery, Firebase, Cloud Run, Apigee) was a major focus.
- **Agent:** Offered **Agent Mode** in VS Code/IntelliJ and the legacy **Gemini CLI** for multi-file analysis, task execution, and MCP tool integrations. *(Official documentation specifically noted that source recitation checking and citation flags were unavailable while running in Agent Mode.)* In Google's replacement (**Google Antigravity**), multi-agent orchestration is now the core paradigm.

#### B. Student Pricing
- **Ordinary Free Plan (Discontinued):** Previously, *Gemini Code Assist for individuals* offered a free tier for individual developers. **This free tier was shut down on June 18, 2026.** *(Its successor, **Google Antigravity**, currently offers an Individual Free tier with a weekly refreshing agent quota and unlimited tab completions.)*
- **Special Student Plan / Discount:** **No standalone student pricing or student discount exists** for Gemini Code Assist. While Google occasionally runs general student promotional bundles for Google AI consumer plans, there is no dedicated student plan for Gemini Code Assist, especially given its discontinuation.
- **Student Verification Requirements:** Not applicable (no standalone student tier for Gemini Code Assist).
- **Paid Plan Options (Legacy / Existing Renewals Only):**
  - **Gemini Code Assist Standard:** Historically priced starting around `$19 USD/user/month` (with 1-year commitment pricing).
  - **Gemini Code Assist Enterprise:** Historically priced at `$45 USD/user/month` (adds private repository code customization and deeper Google Cloud integrations like Apigee).
  - **Current Replacement Tiers (Google Antigravity / Gemini Enterprise):** Antigravity offers an **Individual Free (`$0`)** tier, **Google AI Pro (`$19.99/month`)**, **Google AI Ultra (`$99.99` or `$199.99/month`)**, and **Gemini Enterprise / Google Cloud Pay-As-You-Go** billing.
- **Regional Availability & Usage Limitations:** New purchases of Gemini Code Assist Standard/Enterprise are closed globally as of October 9, 2026. Existing contracts face hard renewal cutoffs in 2027 and are limited to Gemini 3.x models.

#### C. Privacy Settings
- **Source Code Handling:** For Standard and Enterprise tiers under Google Cloud, prompts, IDE code context, and responses are classified as **Customer Data** under Google Cloud Terms of Service and the Cloud Data Processing Addendum (CDPA), encrypted in transit via TLS. Enterprise customization features also supported **Customer-Managed Encryption Keys (CMEK)** via Cloud KMS.
- **AI Model Training:**
  - **Standard & Enterprise (Google Cloud):** Google explicitly commits that customer prompts, codebase contexts, and generated responses are **not used** to train Google's foundational models, and paid tiers included generative AI **IP indemnification**.
  - **Replacement Consumer Tiers (Antigravity Free / Google AI Pro / Ultra):** Governed by the standard **Google Privacy Policy** (`policies.google.com/privacy`), whereas **Antigravity for Business / Enterprise** is governed by the **Google Cloud Privacy Notice** (`cloud.google.com/terms/cloud-privacy-notice`).
- **Available Privacy Controls:**
  - **VPC Service Controls**, Google Cloud IAM policies, and domain network headers (`X-GeminiCodeAssist-Allowed`) for enterprise administrators.
  - Release channel controls (GA vs. Preview).
  - Local CLI/extension ignore rules and permission controls in the successor Antigravity tooling.
- **Protecting Confidential Code:** Organizations still winding down legacy Gemini Code Assist seats should rely on VPC Service Controls, IAM restrictions, and CMEK. Individual students and developers migrating to Google Antigravity or similar tools should review whether they are on a consumer Privacy Policy tier versus a Google Cloud enterprise tier before submitting proprietary code.

---

## 3. Comparison Table

| Tool | Autocomplete | Chat | Agent | Student Pricing | Privacy Controls |
|---|---|---|---|---|---|
| **GitHub Copilot** | **Yes** — Real-time inline & next-edit suggestions (`Tab`) across major IDEs | **Yes** — IDE sidebar, inline chat, & GitHub.com chat | **Yes** — Local Agent Mode, Copilot CLI, & Cloud coding agents | **Free Student Plan (`$0`)** via GitHub Education (13+, proof of enrollment; unlimited completions); separate from Copilot Free (2,000 completions/mo) | Opt-out toggle on individual plans; **no training** on Business/Enterprise; Content Exclusion rules & public-code filter |
| **Cursor** | **Yes** — Predictive multi-line & cross-file **Cursor Tab** (`Tab`) | **Yes** — Codebase-indexed Chat (`Ctrl/⌘ + L`) & Inline Edit (`Ctrl/⌘ + K`) | **Yes** — Autonomous multi-file Agent, Plan Mode, shell execution, & Cloud Agents | **No global student discount** (legacy 1-yr promo ended; uses Hobby Free `$0`, campus promos, or India-only **Cursor Start** at `₹649/mo`) | **Privacy Mode** toggle (0 training + ZDR with model providers); `.cursorignore` exclusions; Cloud Agents run in Privacy Mode by default |
| **Claude Code** | **No** — Not natively included in official CLI or IDE extensions | **Yes** — Terminal, desktop, web, & VS Code/JetBrains chat panels | **Yes** — Primary design: repo-wide edits, shell/test runs, Git workflows, & MCP | **No individual discount** & **not on Free plan** (requires `$20/mo` Pro+ or API); campus access possible only via **Claude for Education** | Opt-out toggle on consumer plans (30-day delete vs. 5-yr training retention); **no training** on Team/Enterprise/Education/API; `.claude/settings.json` deny rules |
| **OpenAI Codex** | **No** — Official CLI & IDE extensions focus on agent/chat edits over ghost text | **Yes** — ChatGPT web, desktop, & Codex IDE extension panel | **Yes** — Open-source Codex CLI, IDE edits, & Codex Cloud background PRs | **No individual discount** (light Free tier `$0`, Plus `$20/mo`); university access via **ChatGPT Edu** | ChatGPT *"Improve the model"* opt-out on personal plans; **no training** on Business/Enterprise/Edu/API; CLI network-off sandbox by default |
| **Gemini Code Assist** *(Sunset / Replaced)* | **Legacy Yes** — Inline completions in VS Code/JetBrains *(Free tier shut down)* | **Legacy Yes** — IDE chat & Google Cloud integrations *(Free tier shut down)* | **Legacy Yes** — Agent Mode & legacy CLI *(no citations in agent mode; replaced by Antigravity)* | **No student plan**; Free/Individual tier **shut down June 18, 2026**; new commercial sales **ended Oct 9, 2026** (replaced by **Google Antigravity**) | **No training** on Standard/Enterprise Customer Data; VPC Service Controls, IAM, & CMEK; successor Antigravity splits Google Privacy Policy vs. Cloud Notice |

---

## 4. Advantages of AI Coding Assistants

1. **Faster Development and Reduced Boilerplate:** AI assistants instantly scaffold repetitive structures—such as REST endpoints, unit tests, configuration files, and data validation—freeing developers to focus on core logic and architecture.
2. **Accelerated Learning for Beginners:** Students can ask chat interfaces to explain error stack traces, unfamiliar syntax, or design patterns step-by-step directly inside their editor instead of sifting through fragmented search results.
3. **Codebase-Wide Understanding:** Modern tools like Cursor, Claude Code, and Copilot index or search multiple files at once, helping developers navigate large repositories and trace how modules depend on one another.
4. **Automated Testing and Debugging:** Agentic workflows can write unit tests, run test suites in the terminal, inspect failing assertions, and propose targeted fixes in an iterative loop.
5. **Multi-File Refactoring and Git Workflows:** Agents can safely update function signatures across dozens of files, update imports, draft clear commit messages, and summarize pull requests.
6. **Flexible Deployment Across Environments:** Whether a developer prefers an AI-native IDE (Cursor), an extension inside an existing IDE (GitHub Copilot), or a terminal-first CLI agent (Claude Code, Codex CLI), there is a workflow suited to every preference.

---

## 5. Privacy and Security Best Practices

When using any AI coding assistant—especially on internships, freelance projects, or university assignments—always follow these essential rules:

- **Never share API keys or passwords:** Never paste `.env` files, database passwords, OAuth tokens, cloud credentials, or private SSH keys into an AI chat prompt. Keep secrets in environment variables ignored by version control and tool ignore files.
- **Check privacy settings:** Before coding on a new tool, open its account or editor settings and verify whether model training is enabled by default. Turn on **Privacy Mode** (Cursor) or disable **model training / improvement** (GitHub Copilot, Claude, ChatGPT/Codex) if you are working on private code.
- **Avoid uploading confidential code:** Do not send proprietary company code, client data, or personally identifiable information (PII) to personal consumer free/pro accounts that lack commercial data-protection agreements. Use `.cursorignore`, `.claude/settings.json` deny rules, or repository Content Exclusions.
- **Review AI-generated code:** Read every line an assistant writes or modifies before accepting it. AI models can introduce subtle logic bugs, deprecated APIs, or security vulnerabilities (such as SQL injection or insecure defaults).
- **Verify generated code before using it:** Always compile, lint, and run automated tests on AI-generated code. Never blindly run terminal commands suggested or executed by an autonomous agent without understanding what the command does—especially commands that modify files, install packages, or access the network.

---

## 6. What I Learned

Comparing these five tools taught me several important lessons about modern AI software development:

1. **AI coding tools are no longer just "autocomplete":** Earlier AI tools focused mainly on predicting the next line of code. Today's ecosystem splits into **inline copilots** (like GitHub Copilot and Cursor Tab) and **agentic CLI/cloud engineers** (like Claude Code and OpenAI Codex) that can plan tasks, edit entire repositories, and run shell tests.
2. **"Free plan" and "Student plan" are very different things:** I learned how important it is to read official eligibility rules carefully. GitHub Copilot offers a true verified student benefit (**Copilot Student**) with unlimited completions, whereas Cursor ended its global student promo (while offering a regional plan in India), and Claude Code and OpenAI Codex rely primarily on university-wide institutional agreements (**Claude for Education** and **ChatGPT Edu**) rather than self-serve student discounts.
3. **Consumer privacy differs drastically from commercial privacy:** On personal plans, prompts and code snippets may be used to train future models unless you actively opt out or turn on Privacy Mode. By contrast, Business, Enterprise, Education, and API tiers generally exclude customer code from model training by default.
4. **The AI developer tool landscape changes rapidly:** Researching **Gemini Code Assist** showed me that even major cloud products can be sunset and replaced quickly (with Google retiring standalone Gemini Code Assist in 2026 and moving developers toward **Google Antigravity** and **Gemini Enterprise**). Always checking official release notes and verification dates is essential in technical documentation.

---

## 7. Conclusion

While all five tools use advanced language models to assist programmers, they serve different workflows, budgets, and privacy requirements:

- **GitHub Copilot** is the most balanced starting point for students because **Copilot Student** provides free verified access with unlimited inline completions across popular IDEs like VS Code and JetBrains.
- **Cursor** is ideal if you want an AI-native editor experience with industry-leading multi-line **Tab** prediction, codebase-indexed chat, and a one-click **Privacy Mode**.
- **Claude Code** and **OpenAI Codex** excel when you want a powerful **terminal/IDE agent** to refactor multi-file projects, execute tests, and automate Git workflows rather than keystroke-by-keystroke autocomplete.
- **Gemini Code Assist** should **not** be chosen for new projects, as Google has shut down its individual tier and ended new commercial sales, directing developers toward **Google Antigravity** and **Gemini Enterprise** instead.

### How to Choose the Right Tool
1. **Check your budget and student status first:** If you are a verified student, start with **GitHub Copilot Student** (`$0`) or check whether your university already provides **ChatGPT Edu** or **Claude for Education**.
2. **Match the tool to your workflow:** Choose **GitHub Copilot** or **Cursor** if you want fast inline typing assistance inside an IDE; choose **Claude Code** or **Codex** if you prefer delegating full multi-file tasks from the terminal or agent panel.
3. **Verify privacy and regional support:** Confirm that the tool is supported in your country and configure privacy settings (opt-outs, Privacy Mode, ignore files) before opening any sensitive project.

---

## 8. Official Documentation

> All links below point to official company portals and were verified as of **December 7, 2026**.

### GitHub Copilot
- **Official Documentation:** [GitHub Copilot Documentation](https://docs.github.com/en/copilot)
- **Plans & Pricing:** [GitHub Copilot Plans](https://github.com/features/copilot/plans) | [Plans for GitHub Copilot (Docs)](https://docs.github.com/en/copilot/about-github-copilot/plans-for-github-copilot)
- **Student Access:** [Access GitHub Copilot for Free as a Student](https://docs.github.com/en/copilot/quickstart/student-access)
- **Privacy Policy:** [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-privacy-statement)

### Cursor
- **Official Documentation:** [Cursor Docs](https://cursor.com/docs)
- **Pricing:** [Cursor Pricing](https://cursor.com/pricing)
- **Student Program:** [Cursor for Students](https://cursor.com/students)
- **Privacy & Security:** [Cursor Privacy Policy](https://cursor.com/privacy) | [Cursor Security](https://cursor.com/security)

### Claude Code (Anthropic)
- **Official Documentation:** [Claude Code Docs](https://code.claude.com/docs)
- **Pricing:** [Claude Pricing](https://claude.com/pricing)
- **Privacy Policy:** [Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy)

### OpenAI Codex
- **Official Documentation:** [OpenAI Codex Developer Docs](https://developers.openai.com/codex) | [Codex CLI on GitHub](https://github.com/openai/codex)
- **Pricing:** [ChatGPT Pricing (includes Codex)](https://chatgpt.com/pricing)
- **Privacy Policy:** [OpenAI Privacy Policy](https://openai.com/policies/privacy-policy)
- **Supported Countries:** [OpenAI Supported Countries](https://developers.openai.com/api/docs/supported-countries)

### Gemini Code Assist & Google Antigravity (Google)
- **Gemini Code Assist Documentation:** [Gemini Code Assist Overview](https://cloud.google.com/gemini/docs/codeassist/overview)
- **Pricing:** [Gemini for Google Cloud Pricing](https://cloud.google.com/gemini/pricing)
- **Release Notes & Lifecycle:** [Gemini for Google Cloud Release Notes](https://cloud.google.com/gemini/docs/release-notes)
- **Privacy Policies:** [Google Cloud Privacy Notice](https://cloud.google.com/terms/cloud-privacy-notice) | [Google Privacy Policy](https://policies.google.com/privacy)
- **Replacement Platform (Google Antigravity):** [Google Antigravity](https://antigravity.google) | [Google Antigravity Docs](https://antigravity.google/docs)

---

## Project Execution and Testing

The repository includes [student_grade_calculator.py](student_grade_calculator.py), a beginner-friendly Python program that collects a student's name and marks for three subjects, validates the inputs, calculates the total and average marks, and prints the final grade.

### Environment
- **Python Version:** Python 3.15.2

### Execution Command
Run the program from the repository root using:

```bash
py student_grade_calculator.py
```

### Sample Test Run
Based on the recorded terminal test run:

- **Execution Status:** Successfully executed without errors
- **Inputs Entered:**
  - Student Name: `divya`
  - Subject 1 Marks: `90`
  - Subject 2 Marks: `95`
  - Subject 3 Marks: `93`
- **Sample Output:**

```text
Enter your name: divya
Enter marks for subject 1: 90
Enter marks for subject 2: 95
Enter marks for subject 3: 93

Student Result
Name: divya
Total: 278
Average: 92.67
Grade: A
```

### Explanation of Test Result
- The program accepted the student name (`divya`) and three valid subject marks (`90`, `95`, and `93`, each within `0` to `100`).
- It summed the three marks to get a total of `278` and divided by `3` to calculate an average of `92.67` (rounded to two decimal places).
- Because the average (`92.67`) is `90` or above, the grading condition assigned grade `A`, and the script completed cleanly with no runtime or input errors.

