# SQL Query Results – Actual vs. Expected Output

Executed via `py run_queries.py` on Python 3.15.2 with default parameters (`department='Computer Science'`, `min_age=20`, `min_avg=75.0`).

| Query # | Query Purpose | Expected Output | Actual Output |
|---|---|---|---|
| **1** | Display all students | 6 rows (`Aarav`, `Meera`, `Karthik`, `Neha`, `Rohan`, `Priya`) | Exact 6 rows returned in `student_id` order |
| **2** | Students in `'Computer Science'` | 2 rows (`1 Aarav`, `2 Meera`) | `1 \| Aarav \| Computer Science \| 20`, `2 \| Meera \| Computer Science \| 22` |
| **3** | Students with `age > 20` | 3 rows (`Neha 21`, `Meera 22`, `Rohan 23`) | `4 \| Neha \| 21`, `2 \| Meera \| 22`, `5 \| Rohan \| 23` |
| **4** | Students alphabetically | `Aarav`, `Karthik`, `Meera`, `Neha`, `Priya`, `Rohan` | Exact alphabetical order returned |
| **5** | Average marks across enrollments | `81.25` | `average_marks = 81.25` |
| **6** | Highest marks | `92.0` | `highest_marks = 92.0` |
| **7** | Join `Students` & `Enrollments` | 8 rows matching student IDs `1`–`6` to marks | 8 rows returned (`88.0`, `92.0`, `90.0`, `76.0`, `84.0`, `80.0`, `68.0`, `72.0`) |
| **8** | Join `Students`, `Courses`, & `Enrollments` | 8 rows with student, department, course, credits, marks | Exact 8 rows with matching course names & credits |
| **9** | Average marks per department (`GROUP BY`) | CS: `90.0` (3), Math: `80.0` (3), Physics: `70.0` (2) | `Computer Science \| 3 \| 90.0`, `Mathematics \| 3 \| 80.0`, `Physics \| 2 \| 70.0` |
| **10** | Departments with `AVG(marks) > 75` (`HAVING`) | CS (`90.0`) and Math (`80.0`); Physics (`70.0`) excluded | `Computer Science \| 90.0`, `Mathematics \| 80.0` |
