# Prevention Plan

1. **Always validate payload types before indexing:** Check `isinstance(payload, dict)` and `isinstance(field, str)` at the service boundary.
2. **Use explicit domain exceptions:** Use custom exceptions like `DuplicateStudentError` instead of built-in `LookupError` / `ValueError` collisions.
3. **Require regression tests in CI:** Every fixed bug must add a test case in `tests/` that reproduces the failure before the fix and passes afterward.
4. **Keep logs safe:** Never log raw request bodies, emails, passwords, or tokens—log only `student_id` or safe error types.
