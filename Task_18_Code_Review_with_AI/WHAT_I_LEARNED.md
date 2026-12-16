# What I Learned – AI-Assisted Code Review

1. **Always write my own review first:** Reading the code myself before asking AI prevents me from anchoring on AI's mistakes or missing obvious context like existing `try/finally` blocks.
2. **Classify AI feedback critically:** Out of 10 AI comments across the 3 real PRs, 3 were false positives (`validate_envelope()` scope mismatch, `try/finally` oversight, and invalid Django `select_related` advice).
3. **Small focused PRs are easiest to review:** `danidee111/Lab07-CloudRun-Service-Deploy-1#1` (`+3/-3`) and `Alona-Benediuk/RoamNest#42` (`prefetch_related` + test) show how targeted PRs with regression tests give high confidence.
4. **Never fabricate peer reviews:** Leaving classmate templates clearly marked as pending keeps documentation honest and audit-ready.
