# AI Review Summary

Across all three real GitHub pull requests, the AI code reviewer produced both helpful observations and clear false positives:

| Review Case | Valid / Useful Comments | Partially Valid / Needs Info | False Positives Found |
|---|---|---|---|
| **Review 1 (`CBIIT/nci-sip-mcp#1042`)** | Noted stronger combined table assertions | Asked to verify deleted `schema`/digest cases in earlier lines (`1–78`) | Suggested changing `validate_envelope()` even though the PR only refactored test code |
| **Review 2 (`danidee111/Lab07-CloudRun-Service-Deploy-1#1`)** | Confirmed CWE-89 parameterized SQL fix | Noted checking `ITEM_COLUMNS` and adding a SQLi test | Claimed `conn.close()` lacked `try/finally`, ignoring lines `293–303` already in the diff |
| **Review 3 (`Alona-Benediuk/RoamNest#42`)** | Confirmed `CaptureQueriesContext` prevents N+1 regression | Noted hardcoded `7` query count trade-off | Suggested `select_related` for a one-to-many relation where Django requires `prefetch_related` |

## Key Takeaway
AI reviewers are fast at spotting common patterns (parameterized SQL, N+1 tests, duplicated loops), but frequently misread surrounding diff lines or suggest wrong framework APIs—making human review essential.
