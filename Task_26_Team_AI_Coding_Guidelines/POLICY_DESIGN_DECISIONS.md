# Policy Design Decisions & Trade-Offs

## Decision 1: Allowing AI Assistance While Requiring Full Human Responsibility
- **Decision:** Permit approved AI tools across coding, testing, debugging, and documentation, while holding the committing developer accountable for every line merged.
- **Alternative:** Ban AI tools completely, or allow unreviewed AI commits when tests pass.
- **Trade-Off:** Requiring human review and understanding adds review time compared to blind auto-accepting, but captures AI productivity gains without sacrificing maintainability, security, or team code ownership.

## Decision 2: Prohibiting Confidential Data & Secrets in Unapproved AI Tools
- **Decision:** Forbid pasting secrets, personal data, or proprietary source code into unapproved consumer AI tools, and require `.env` in `.gitignore` plus `.env.example` placeholders.
- **Alternative:** Allow any free consumer AI chat without privacy controls.
- **Trade-Off:** Restricting tools to approved workspaces with privacy controls requires upfront setup and occasional manual scrubbing of logs, but protects user privacy, client confidentiality, and credential security.
