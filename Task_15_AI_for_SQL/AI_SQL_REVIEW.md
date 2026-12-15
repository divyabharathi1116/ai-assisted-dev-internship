# AI SQL Review – Evaluating & Correcting AI-Generated Queries

## 1. What SQL AI Generated
An AI assistant drafted all 10 SQL queries covering basic `SELECT` / `WHERE` / `ORDER BY` queries, aggregate functions (`AVG`, `MAX`), `INNER JOIN`s across 2 and 3 tables, and `GROUP BY` / `HAVING` aggregations.

## 2. Which Queries Were Correct Initially
Queries **1, 4, 5, 6, 7, and 8** ran accurately right away once table and column names matched `database.py` (`Students`, `Courses`, `Enrollments`).

## 3. Which Queries Needed Correction & Why
1. **Query 10 (`WHERE` vs. `HAVING`):** An initial AI draft placed `AVG(marks) > 75` inside a `WHERE` clause (`WHERE AVG(marks) > 75`), which causes a SQL syntax/logic error (`OperationalError: misuse of aggregate: AVG()`) because `WHERE` runs before grouping. **Fix:** Moved the condition into `HAVING AVG(e.marks) > ?`.
2. **Queries 2, 3, and 10 (String Formatting vs. Parameterized SQL):** Initial Python examples used f-strings (`WHERE department = '{dept}'`), risking SQL injection. **Fix:** Replaced f-strings with SQLite `?` placeholders (`conn.execute(sql, params)`).
3. **Query 9 & 10 (Missing Table Aliases):** Multi-table joins originally repeated long table names (`Students.department`, `Enrollments.marks`). **Fix:** Added clear aliases (`s`, `c`, `e`, `avg_marks`) for readability.

## 4. What I Learned About SQL
- `WHERE` filters individual rows before aggregation, while `HAVING` filters grouped rows after `GROUP BY`.
- Always use parameterized SQL (`?` placeholders in SQLite) whenever accepting user-supplied values.
- Manual hand-checks on small fictional datasets immediately reveal subtle join or aggregation mistakes.
