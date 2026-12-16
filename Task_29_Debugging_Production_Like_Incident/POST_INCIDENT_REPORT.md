# Post-Incident Report (Practice Incident)

> **Note:** This documents a **simulated practice incident** created for debugging training, not a real customer outage.

## 1. Incident Summary
Invalid/malformed `POST /register` payloads and mixed-case duplicate emails caused HTTP `500` crashes, misleading `409` responses, and duplicate student entries in the practice Student Registration API.

## 2. Impact
- Null/non-JSON registration requests failed with `500 Internal Server Error` instead of `400 Bad Request`.
- Requests missing `"email"` received `409 Conflict` instead of `400 Bad Request`.
- Mixed-case emails bypassed uniqueness validation.

## 3. Timeline
- **T+00 min:** Initial buggy `student_service.py` ran in local reproduction check.
- **T+02 min:** Captured `AttributeError`, `TypeError`, and misclassified `LookupError` (`KeyError`) in timestamped logs (`LOG_ANALYSIS.md`).
- **T+05 min:** Reviewed AI debugging suggestions (`AI_DEBUGGING_LOG.md`).
- **T+08 min:** Applied root-cause fixes in `student_service.py` and `app.py`, added 14 `pytest` regression tests (`14 passed in 0.17s`).

## 4. Detection Method
Detected by sending invalid, null, missing-field, and mixed-case duplicate test requests and inspecting timestamped `ERROR`/`WARNING` logs.

## 5. Root Cause
1. Direct dictionary indexing (`payload["email"].strip()`) without validating `dict` or `str` types.
2. Catching broad `LookupError` in `app.py`, which accidentally caught `KeyError`.
3. Comparing emails without `.lower()` normalization.

## 6. Contributing Factors
- Absence of regression tests for `None` fields, missing keys, non-JSON bodies, and case-insensitive duplicates prior to release.

## 7. Fix Applied
- Added `DuplicateStudentError` in `student_service.py` and updated `app.py` to catch `DuplicateStudentError` (`409`) instead of `LookupError`.
- Added strict `isinstance(payload, dict)` and non-empty `str` checks returning `ValueError` (`400`).
- Normalized emails with `.strip().lower()`.

## 8. Tests Performed
Executed `$env:PYTHONPATH="."; py -B -m pytest -v -p no:cacheprovider`: **14 passed in 0.17s** (health check, valid normalization, case-insensitive duplicates, 8 malformed/null/missing-field inputs, and mocked internal `500` error check).

## 9. Prevention Steps
See [PREVENTION_PLAN.md](PREVENTION_PLAN.md).

## 10. Lessons Learned
- Never catch broad parent exceptions (`LookupError`, `Exception`) for business logic errors—use explicit custom exceptions (`DuplicateStudentError`).
- Always write regression tests covering `None`, missing keys, non-JSON bodies, and case normalization.
