# Manual Verification of All 10 SQL Queries

Every query result from `run_queries.py` was checked by hand against the fictional seed records in `create_database.py`:

- **Seed Data Recap:**
  - `Students`: 6 students (`Aarav 20 CS`, `Meera 22 CS`, `Karthik 19 Math`, `Neha 21 Math`, `Rohan 23 Physics`, `Priya 20 Physics`).
  - `Enrollments`: 8 records with marks `88.0, 92.0, 90.0, 76.0, 84.0, 80.0, 68.0, 72.0`.

## Hand-Checked Verification
1. **Query 1:** Counted 6 student IDs (`1` to `6`) → matches 6 rows returned.
2. **Query 2 (`Computer Science`):** Only ID `1` (`Aarav`) and ID `2` (`Meera`) belong to Computer Science → matches 2 rows.
3. **Query 3 (`age > 20`):** Ages are `20, 22, 19, 21, 23, 20`. Strictly greater than `20` leaves `21 (Neha)`, `22 (Meera)`, `23 (Rohan)` (`20` is excluded) → matches 3 rows.
4. **Query 4 (Alphabetical):** `Aarav < Karthik < Meera < Neha < Priya < Rohan` → matches output order.
5. **Query 5 (`AVG(marks)`):** Sum = `88 + 92 + 90 + 76 + 84 + 80 + 68 + 72 = 650.0`. `650.0 / 8 = 81.25` → matches `81.25`.
6. **Query 6 (`MAX(marks)`):** Highest value among `[88, 92, 90, 76, 84, 80, 68, 72]` is `92.0` → matches `92.0`.
7. **Query 7 (2-table `INNER JOIN`):** Each of the 8 enrollments maps to a valid `student_id` (`1, 1, 2, 3, 4, 4, 5, 6`) → matches 8 joined rows.
8. **Query 8 (3-table `INNER JOIN`):** Checked `101 = Python Programming (4)`, `102 = Database Systems (3)`, `103 = Linear Algebra (4)`, `104 = Quantum Basics (3)` against each `course_id` → all 8 rows match.
9. **Query 9 (`GROUP BY department`):**
   - Computer Science (IDs `1, 2`): `(88 + 92 + 90) / 3 = 270 / 3 = 90.0` (3 enrollments)
   - Mathematics (IDs `3, 4`): `(76 + 84 + 80) / 3 = 240 / 3 = 80.0` (3 enrollments)
   - Physics (IDs `5, 6`): `(68 + 72) / 2 = 140 / 2 = 70.0` (2 enrollments)
   → Matches SQL output (`90.0`, `80.0`, `70.0`) exactly.
10. **Query 10 (`HAVING AVG(marks) > 75`):** Only `90.0` (CS) and `80.0` (Math) exceed `75.0`; `70.0` (Physics) is excluded → matches 2 rows returned.
