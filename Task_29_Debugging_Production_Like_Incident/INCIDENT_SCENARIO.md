# Practice Incident Scenario (Simulated)

> **Disclaimer:** This is a **deliberately created practice incident** in a local Flask training API—not a real customer production outage.

## Context
A Flask Student Registration API (`POST /register`, `GET /students`, `GET /health`) was deployed locally for practice testing. Clients intermittently sent malformed payloads (null `email`, missing `email` key, or non-JSON body) and mixed-case duplicate registrations (`Aarav@Example.EDU` after `aarav@example.edu`).

## Symptoms Observed
1. Requests with `"email": null` or non-JSON bodies crashed with HTTP `500 Internal Server Error`.
2. Requests missing the `"email"` key returned misleading HTTP `409` duplicate errors instead of `400`.
3. Mixed-case duplicate emails registered as duplicate student records (`201 Created`) instead of `409 Conflict`.
