# What I Learned – Shipping a Full-Stack Flask App with AI

1. **Enforce strict secret handling:** Never fall back to a default secret key in `app.py`; failing fast when `FLASK_SECRET_KEY` is missing prevents accidental insecure deployments.
2. **Isolate every query by `user_id`:** Always include `WHERE id = ? AND user_id = ?` so authenticated users cannot access or delete another student's tasks by guessing IDs.
3. **Test security behaviors explicitly:** Writing `pytest` tests for CSRF (`403`), unauthenticated redirects (`302`), and cross-user isolation (`404`) gives real proof that security rules work.
