Done: Created a fictional student database and used AI to generate, execute and manually verify ten SQL queries, including joins and aggregations.

# Student Database SQL Query Analysis

## Overview
A beginner-friendly Python and SQLite project demonstrating how to design a 3-table relational schema (`Students`, `Courses`, `Enrollments`), populate it with fictional records, execute 10 SQL queries (filtering, sorting, aggregations, multi-table `INNER JOIN`s, `GROUP BY`, and `HAVING`), and verify every result manually.

## Project Files
- `database.py` — SQLite connection helper and table creation (`PRAGMA foreign_keys = ON`).
- `create_database.py` — Inserts 6 fictional students, 4 courses, and 8 enrollments.
- `queries.sql` — All 10 SQL queries with clear aliases (`s`, `c`, `e`).
- `run_queries.py` — Runs all 10 queries with parameterized SQL (`?`) and formats results as tables.
- `DATABASE_SCHEMA.md` — Table columns, types, and foreign-key relationships.
- `QUERY_EXPLANATIONS.md` — Beginner-friendly explanations of all 10 queries and SQL clauses.
- `QUERY_RESULTS.md` — Expected vs. actual observed query outputs.
- `MANUAL_VERIFICATION.md` — Step-by-step hand calculations checking each query.
- `AI_SQL_REVIEW.md` — Review of AI-generated SQL and corrections made.

## Setup Instructions
- **Python 3** (verified on **Python 3.15.2**; uses built-in `sqlite3` — no extra packages required).

```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_15_AI_for_SQL
```

## Execution Commands
1. Create and populate the fictional database:
   ```powershell
   py create_database.py
   ```
2. Run all 10 SQL queries (with default parameters):
   ```powershell
   py run_queries.py
   ```
3. *(Optional)* Pass custom parameterized values safely:
   ```powershell
   py run_queries.py --department "Mathematics" --min-age 20 --min-avg 78
   ```

## What I Learned
- **SQL clause order matters:** `WHERE` filters rows before `GROUP BY`, whereas `HAVING` filters grouped aggregates afterward.
- **Parameterized queries protect data:** Using `?` placeholders prevents SQL injection even when users pass custom filter arguments.
- **Manual math verifies SQL logic:** Hand-computing department averages (`90.0`, `80.0`, `70.0`) on small fictional datasets confirms `JOIN` and `GROUP BY` queries did not double-count rows.
