# NL to SQL Compiler

## Overview

The **NL to SQL Compiler** is a Natural Language Processing (NLP) based compiler that converts user queries written in natural language into SQL statements. The generated SQL queries are executed on an SQLite database, and the results are returned to the user.

The project follows a traditional compiler design approach consisting of lexical analysis, parsing, semantic analysis, optimization, and code generation phases.

---

## Features

* Convert Natural Language (NL) queries into SQL queries.
* Execute generated SQL queries on an SQLite database.
* Support for:

  * SELECT queries
  * INSERT queries
  * UPDATE queries
  * DELETE queries
  * Aggregate functions (COUNT, SUM, AVG, MAX, MIN)
  * Sorting (ORDER BY)
  * Conditional filtering (WHERE)
  * Basic DDL operations:

    * CREATE TABLE
    * ALTER TABLE
    * DROP TABLE
    * TRUNCATE TABLE
* Semantic validation using schema information.
* Query optimization for redundant conditions.
* User-friendly command-line interface.

---

## Compiler Architecture

The compiler follows the pipeline shown below:

```text
Natural Language Query
            │
            ▼
+---------------------+
|      Lexer          |
|  (Token Generation) |
+---------------------+
            │
            ▼
+---------------------+
|      Parser         |
|   (AST Creation)    |
+---------------------+
            │
            ▼
+---------------------+
| Semantic Analyzer   |
| (Type & Schema Check)|
+---------------------+
            │
            ▼
+---------------------+
|     Optimizer       |
| (Condition Simplify)|
+---------------------+
            │
            ▼
+---------------------+
|   SQL Generator     |
+---------------------+
            │
            ▼
+---------------------+
| SQLite Execution    |
+---------------------+
            │
            ▼
        Query Result
```

---

## Project Structure

```text
NL-2-SQL-Compiler/
│
├── __pycache__/
├── .pytest_cache/
│
├── codegen/
│   ├── __pycache__/
│   ├── __init__.py
│   └── sql_generator.py
│
├── executor/
│   └── __init__.py
│
├── history/
│   ├── __pycache__/
│   ├── __init__.py
│   └── history_manager.py
│
├── lexer/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── synonyms.py
│   └── tokenizer.py
│
├── optimizer/
│   ├── __pycache__/
│   ├── __init__.py
│   └── optimizer.py
│
├── parser/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── grammar.py
│   └── parse_tree.py
│
├── semantic/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── analyzer.py
│   └── symbol_table.py
│
├── tests/
│   ├── __pycache__/
│   └── test_integration.py
│
├── utils/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── error_reporter.py
│   └── errors.py
│
├── .gitignore
├── main.py
├── query_history.db
├── README.md
├── schema.json
├── student_data.db
└── TECHNICAL_WALKTHROUGH.md

```

---

## Supported Query Examples

### SELECT

**Natural Language**

```text
Show students
```

**Generated SQL**

```sql
SELECT * FROM Students;
```

---

### WHERE Clause

**Natural Language**

```text
Show students whose age greater than 20
```

**Generated SQL**

```sql
SELECT * FROM Students
WHERE Age > 20;
```

---

### Sorting

**Natural Language**

```text
Show students sorted by CGPA descending
```

**Generated SQL**

```sql
SELECT * FROM Students
ORDER BY CGPA DESC;
```

---

### INSERT

**Natural Language**

```text
Add student named Ali with StudentID 101 and age 20 and CGPA 3.5 and semester 4
```

**Generated SQL**

```sql
INSERT INTO Students
(StudentID, Name, Age, CGPA, Semester)
VALUES (101, 'Ali', 20, 3.5, 4);
```

---

### UPDATE

**Natural Language**

```text
Update CGPA of student whose StudentID equal to 101 to 3.9
```

**Generated SQL**

```sql
UPDATE Students
SET CGPA = 3.9
WHERE StudentID = 101;
```

---

### DELETE

**Natural Language**

```text
Delete students whose age less than 18
```

**Generated SQL**

```sql
DELETE FROM Students
WHERE Age < 18;
```

---

## Installation

### Clone the Repository

```bash
git https://github.com/rehanali1092/NL-2-SQL-Compiler-.git
cd NL-to-SQL-Compiler
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

## Running the Project

Execute:

```bash
python main.py
```

Example:

```text
Enter Query:
Show students whose CGPA greater than 3 sorted by CGPA descending
```

Generated SQL:

```sql
SELECT * FROM Students
WHERE CGPA > 3
ORDER BY CGPA DESC;
```

---

## Database

The project uses **SQLite** as the backend database.

Database file:

```text
student_data.db
```

Current schema:

```text
Students(
    StudentID INTEGER,
    Name TEXT,
    Age INTEGER,
    CGPA REAL,
    Semester INTEGER
)
```

---

## Query Constraints

Current limitations include:

* Specific column selection is not supported.
* JOIN queries are not supported.
* Nested SQL queries are not supported.
* BETWEEN operator is not directly supported.
* Multi-column sorting is not supported.
* Multiple attribute updates in a single query are not supported.
* Optimizer works only for simple AND conditions.
* Compiler depends on predefined schema information.

---

## Future Enhancements

* Support for JOIN operations.
* Support for nested SQL queries.
* Support for BETWEEN operator.
* Multi-table database support.
* GUI/Web-based interface.
* Integration with Large Language Models (LLMs).
* Automatic schema discovery.
* Voice-based query input.

---

## Technologies Used

* Python
* SQLite
* Compiler Design Concepts
* Natural Language Processing (NLP)

---

## Group Members

* **Rehan Ali**
* **Muhammad Yasir**

---

## Instructor

**Mr. Ramzan Shahid Khan**

# NL-2-SQL-Compiler-
