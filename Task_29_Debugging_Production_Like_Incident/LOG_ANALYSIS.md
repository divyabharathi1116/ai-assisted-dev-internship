# Log Analysis (Captured Output)

## Actual Log Lines Captured Before Fix
```text
2026-12-16 10:13:26 | INFO | student_registration_api | Registered student_id=1
2026-12-16 10:13:26 | INFO | student_registration_api | Registered student_id=2
2026-12-16 10:13:26 | ERROR | student_registration_api | Unhandled registration error (AttributeError): 'NoneType' object has no attribute 'strip'
2026-12-16 10:13:26 | WARNING | student_registration_api | Duplicate registration attempt rejected.
2026-12-16 10:13:26 | ERROR | student_registration_api | Unhandled registration error (TypeError): 'NoneType' object is not subscriptable
```

## What the Logs Revealed
1. **Line 3 (`ERROR | AttributeError`):** `payload["email"].strip()` failed when `email` was `None`.
2. **Line 4 (`WARNING | Duplicate registration attempt`):** Actually triggered by `KeyError('email')` because Python's `KeyError` inherits from `LookupError`!
3. **Line 5 (`ERROR | TypeError`):** `request.get_json(silent=True)` returned `None` on non-JSON input, causing `payload["name"]` to fail.
4. **Privacy Check:** Notice zero raw email addresses or personal payloads were printed in `ERROR` or `WARNING` logs.
