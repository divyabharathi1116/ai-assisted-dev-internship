# Database Schema – Fictional Student Records

Database Engine: **SQLite** (`student_records.db`)  
Foreign Keys Enabled: `PRAGMA foreign_keys = ON`

---

## 1. `Students` Table
| Column | Type | Constraints | Description |
|---|---|---|---|
| `student_id` | `INTEGER` | `PRIMARY KEY` | Unique fictional student ID (`1`–`6`). |
| `student_name` | `TEXT` | `NOT NULL` | Fictional first name. |
| `department` | `TEXT` | `NOT NULL` | Academic department (`Computer Science`, `Mathematics`, `Physics`). |
| `age` | `INTEGER` | `NOT NULL` | Student age (`19`–`23`). |

## 2. `Courses` Table
| Column | Type | Constraints | Description |
|---|---|---|---|
| `course_id` | `INTEGER` | `PRIMARY KEY` | Unique fictional course ID (`101`–`104`). |
| `course_name` | `TEXT` | `NOT NULL` | Name of the course. |
| `credits` | `INTEGER` | `NOT NULL` | Course credit weight (`3` or `4`). |

## 3. `Enrollments` Table
| Column | Type | Constraints | Description |
|---|---|---|---|
| `enrollment_id` | `INTEGER` | `PRIMARY KEY` | Unique enrollment record ID (`1`–`8`). |
| `student_id` | `INTEGER` | `NOT NULL`, `FOREIGN KEY -> Students(student_id)` | References the enrolled student. |
| `course_id` | `INTEGER` | `NOT NULL`, `FOREIGN KEY -> Courses(course_id)` | References the enrolled course. |
| `marks` | `REAL` | `NOT NULL` | Fictional numeric marks (`68.0`–`92.0`). |
