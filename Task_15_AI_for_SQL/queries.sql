-- Ten SQL Queries for Student Database Analysis

-- Query 1: Display all students
SELECT s.student_id, s.student_name, s.department, s.age
FROM Students AS s
ORDER BY s.student_id ASC;

-- Query 2: Find students from a particular department (example: 'Computer Science')
SELECT s.student_id, s.student_name, s.department, s.age
FROM Students AS s
WHERE s.department = 'Computer Science'
ORDER BY s.student_id ASC;

-- Query 3: Find students older than a specified age (example: 20)
SELECT s.student_id, s.student_name, s.department, s.age
FROM Students AS s
WHERE s.age > 20
ORDER BY s.age ASC, s.student_id ASC;

-- Query 4: Display students in alphabetical order
SELECT s.student_id, s.student_name, s.department, s.age
FROM Students AS s
ORDER BY s.student_name ASC;

-- Query 5: Calculate the average marks across all enrollments
SELECT ROUND(AVG(e.marks), 2) AS average_marks
FROM Enrollments AS e;

-- Query 6: Find the highest marks across all enrollments
SELECT MAX(e.marks) AS highest_marks
FROM Enrollments AS e;

-- Query 7: Join Students and Enrollments to display student marks
SELECT s.student_id, s.student_name, e.course_id, e.marks
FROM Students AS s
INNER JOIN Enrollments AS e ON s.student_id = e.student_id
ORDER BY e.enrollment_id ASC;

-- Query 8: Join Students, Courses, and Enrollments to display course enrolments
SELECT s.student_name, s.department, c.course_name, c.credits, e.marks
FROM Enrollments AS e
INNER JOIN Students AS s ON e.student_id = s.student_id
INNER JOIN Courses AS c ON e.course_id = c.course_id
ORDER BY e.enrollment_id ASC;

-- Query 9: Calculate average marks for each department using GROUP BY
SELECT s.department, COUNT(e.enrollment_id) AS total_enrollments, ROUND(AVG(e.marks), 2) AS avg_marks
FROM Students AS s
INNER JOIN Enrollments AS e ON s.student_id = e.student_id
GROUP BY s.department
ORDER BY avg_marks DESC;

-- Query 10: Find departments with an average mark above a specified value using HAVING (example: 75)
SELECT s.department, ROUND(AVG(e.marks), 2) AS avg_marks
FROM Students AS s
INNER JOIN Enrollments AS e ON s.student_id = e.student_id
GROUP BY s.department
HAVING AVG(e.marks) > 75
ORDER BY avg_marks DESC;
