# SQL Query Explanations (Simple English)

## Key SQL Clauses Used
- **`WHERE`:** Filters individual rows *before* any grouping happens (e.g., `WHERE s.department = ?` or `WHERE s.age > ?`).
- **`ORDER BY`:** Sorts the output rows in ascending (`ASC`) or descending (`DESC`) order.
- **`INNER JOIN`:** Combines matching rows from two tables based on a shared key (such as `s.student_id = e.student_id`).
- **`GROUP BY`:** Groups rows sharing the same column value (such as `s.department`) so aggregate functions like `AVG()` and `COUNT()` run once per group.
- **`HAVING`:** Filters grouped results *after* `GROUP BY` and aggregation run (used with `AVG(e.marks) > ?` because `WHERE` cannot filter aggregate values).

---

## Explanations of All 10 Queries

1. **Query 1 (Display all students):** Selects all four columns from `Students` (aliased as `s`) and sorts by `s.student_id ASC`.
2. **Query 2 (Filter by department):** Uses `WHERE s.department = ?` (parameterized) to return only students in `'Computer Science'`.
3. **Query 3 (Students older than a specified age):** Uses `WHERE s.age > ?` (parameterized, default `20`) and sorts youngest-to-oldest above that age.
4. **Query 4 (Alphabetical order):** Uses `ORDER BY s.student_name ASC` to sort students from A to Z.
5. **Query 5 (Average marks):** Uses `AVG(e.marks)` across all rows in `Enrollments` (`e`), rounded to 2 decimal places with `ROUND(..., 2)`.
6. **Query 6 (Highest marks):** Uses `MAX(e.marks)` to find the top score in `Enrollments`.
7. **Query 7 (Join Students and Enrollments):** Joins `Students` (`s`) with `Enrollments` (`e`) on `s.student_id = e.student_id` to pair each student name with their marks.
8. **Query 8 (3-Table Join):** Joins `Enrollments` (`e`) with both `Students` (`s`) and `Courses` (`c`) so each row shows the student name, department, course name, credits, and marks.
9. **Query 9 (Department averages with `GROUP BY`):** Joins `Students` and `Enrollments`, groups by `s.department`, counts enrollments, and computes each department's rounded average mark.
10. **Query 10 (Filter department averages with `HAVING`):** Builds on Query 9 and adds `HAVING AVG(e.marks) > ?` (default `75.0`) so only high-averaging departments appear.
