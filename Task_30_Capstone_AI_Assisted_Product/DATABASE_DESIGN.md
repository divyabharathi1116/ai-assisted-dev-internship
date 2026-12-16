# Database Design – Student Career Roadmap Advisor

## Engine
SQLite3 with `PRAGMA foreign_keys = ON`.

## Tables

### 1. `student_profiles`
| Column | Type | Constraints | Purpose |
| --- | --- | --- | --- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique student profile ID |
| `student_name` | `TEXT` | `NOT NULL` | Student display name |
| `stream` | `TEXT` | `NOT NULL` | Class 12 academic stream |
| `interest` | `TEXT` | `NOT NULL` | Selected interest area |
| `budget` | `TEXT` | `NOT NULL` | Budget tier preference |
| `percentage` | `REAL` | `NOT NULL` | Validated percentage (`0.0 - 100.0`) |
| `created_at` | `TEXT` | `NOT NULL` | UTC timestamp |

### 2. `roadmaps`
| Column | Type | Constraints | Purpose |
| --- | --- | --- | --- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique saved roadmap ID |
| `profile_id` | `INTEGER` | `NOT NULL`, `FOREIGN KEY -> student_profiles(id) ON DELETE CASCADE` | Links roadmap to profile |
| `pathway_title` | `TEXT` | `NOT NULL` | Matched career track title |
| `degree_options_json` | `TEXT` | `NOT NULL` | JSON array of degree/diploma choices |
| `target_roles_json` | `TEXT` | `NOT NULL` | JSON array of entry-level roles |
| `entrance_exams_json` | `TEXT` | `NOT NULL` | JSON array of entrance exams |
| `roadmap_steps_json` | `TEXT` | `NOT NULL` | JSON array of 3-stage plan steps |
| `skills_json` | `TEXT` | `NOT NULL` | JSON array of core skills |
| `eligibility_note` | `TEXT` | `NOT NULL` | Score-band explanation |
| `budget_tip` | `TEXT` | `NOT NULL` | Budget-tier suggestion |
| `created_at` | `TEXT` | `NOT NULL` | UTC timestamp |
