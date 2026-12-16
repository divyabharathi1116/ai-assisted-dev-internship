# System Architecture – Student Career Roadmap Advisor

## Layered Structure
```text
Browser (HTML / CSS / JS)
   │ HTTP GET / POST
   ▼
app.py (Flask Routes & Form Handling)
   ├──► career_engine.py (Validation + Rule-Based Pathway Matching)
   └──► database.py (Parameterized SQLite Read/Write)
           │
           ▼
     career_advisor.db (student_profiles + roadmaps tables)
```

## Module Responsibilities
- **`app.py`:** Defines `create_app(db_path=None)` factory, configures database path and secret key, handles HTTP routes (`/`, `/advisor`, `/roadmap/<id>`, `/resources`), and returns HTTP `400` on invalid submissions or `404` on unknown IDs.
- **`career_engine.py`:** Contains valid option constants, curated `PATHWAY_RULES`, `validate_student_input()`, and `build_career_roadmap()`. Contains zero Flask or SQLite dependencies so it can be unit-tested independently.
- **`database.py`:** Manages SQLite schema creation (`init_db`), insertion (`save_roadmap`), single record lookup (`get_roadmap_by_id`), and list queries (`list_recent_roadmaps`).
- **`static/script.js`:** Enhances client UX with progressive JavaScript (resource filtering and skill checklist tracking).
