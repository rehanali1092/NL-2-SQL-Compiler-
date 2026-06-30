import pytest

from main import compile_query

CASES = [
    # ── DML SELECT (12) ──────────────────────────────────────────────
    ("Show all students",
     "SELECT * FROM Students;"),
    ("Show students with CGPA greater than 3",
     "SELECT * FROM Students WHERE CGPA > 3;"),
    ("List students whose age is less than 22",
     "SELECT * FROM Students WHERE Age < 22;"),
    ("Find students with CGPA equal to 4.0",
     "SELECT * FROM Students WHERE CGPA = 4.0;"),
    ("Show students with CGPA at least 3.5",
     "SELECT * FROM Students WHERE CGPA >= 3.5;"),
    ("Get students with age at most 20",
     "SELECT * FROM Students WHERE Age <= 20;"),
    ("Display students whose CGPA is not equal to 2.0",
     "SELECT * FROM Students WHERE CGPA != 2.0;"),
    ("Show students whose CGPA greater than 3 and age less than 25",
     "SELECT * FROM Students WHERE CGPA > 3 AND Age < 25;"),
    ("Show students where CGPA equals 4.0 or age less than 20",
     "SELECT * FROM Students WHERE CGPA = 4.0 OR Age < 20;"),
    ("Show students sorted by CGPA descending",
     "SELECT * FROM Students ORDER BY CGPA DESC;"),
    ("List students ordered by age ascending",
     "SELECT * FROM Students ORDER BY Age ASC;"),
    ("Show students with CGPA at least 3.5 sorted by name ascending",
     "SELECT * FROM Students WHERE CGPA >= 3.5 ORDER BY Name ASC;"),
    # ── DML INSERT (3) ───────────────────────────────────────────────
    ("Add a new student named Ali with CGPA 3.5",
     "INSERT INTO Students (Name, CGPA) VALUES ('Ali', 3.5);"),
    ("Add student named Sara with age 20 and CGPA 3.8",
     "INSERT INTO Students (Name, Age, CGPA) VALUES ('Sara', 20, 3.8);"),
    ("Register student named Umar aged 22 semester 4",
     "INSERT INTO Students (Name, Age, Semester) VALUES ('Umar', 22, 4);"),
    # ── DML UPDATE (3) ───────────────────────────────────────────────
    ("Update CGPA of student Ali to 3.9",
     "UPDATE Students SET CGPA = 3.9 WHERE Name = 'Ali';"),
    ("Change age of student Sara to 21",
     "UPDATE Students SET Age = 21 WHERE Name = 'Sara';"),
    ("Modify semester of student whose CGPA equals 4.0 to 6",
     "UPDATE Students SET Semester = 6 WHERE CGPA = 4.0;"),
    # ── DML DELETE (3) ───────────────────────────────────────────────
    ("Delete students whose age is less than 18",
     "DELETE FROM Students WHERE Age < 18;"),
    ("Remove student named Ali",
     "DELETE FROM Students WHERE Name = 'Ali';"),
    ("Erase students with CGPA less than 1.5",
     "DELETE FROM Students WHERE CGPA < 1.5;"),
    # ── DDL (7) ──────────────────────────────────────────────────────
    ("Create a table named Courses with columns CourseID integer and Title text",
     "CREATE TABLE Courses (CourseID INT, Title VARCHAR(100));"),
    ("Make a table named Departments with DeptID integer and DeptName text",
     "CREATE TABLE Departments (DeptID INT, DeptName VARCHAR(100));"),
    ("Add a column Email to the Students table",
     "ALTER TABLE Students ADD Email VARCHAR(100);"),
    ("Remove column Semester from Students table",
     "ALTER TABLE Students DROP COLUMN Semester;"),
    ("Rename column Name to FullName in Students table",
     "ALTER TABLE Students RENAME COLUMN Name TO FullName;"),
    ("Drop the Courses table",
     "DROP TABLE Courses;"),
    ("Empty the Students table",
     "TRUNCATE TABLE Students;"),
    # ── AGGREGATE (8) ────────────────────────────────────────────────
    ("How many students are there",
     "SELECT COUNT(*) FROM Students;"),
    ("Count students with CGPA greater than 3",
     "SELECT COUNT(*) FROM Students WHERE CGPA > 3;"),
    ("Show average CGPA of students",
     "SELECT AVG(CGPA) FROM Students;"),
    ("What is the total CGPA of all students",
     "SELECT SUM(CGPA) FROM Students;"),
    ("Show highest CGPA among students",
     "SELECT MAX(CGPA) FROM Students;"),
    ("Find the lowest age among students",
     "SELECT MIN(Age) FROM Students;"),
    ("Show average CGPA grouped by semester",
     "SELECT Semester, AVG(CGPA) FROM Students GROUP BY Semester;"),
    ("Count students per semester where CGPA is greater than 2.5",
     "SELECT Semester, COUNT(*) FROM Students WHERE CGPA > 2.5 GROUP BY Semester;"),
]


@pytest.mark.parametrize("nl_input, expected_sql", CASES)
def test_query(nl_input: str, expected_sql: str) -> None:
    assert compile_query(nl_input) == expected_sql
