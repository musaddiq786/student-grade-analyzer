# Student Grade Analyzer

## Project Overview
A command-line program written in Python. You enter marks for each student in three subjects, and it prints a report per student (total, average, grade, pass/fail) and a summary for the whole class.

## Features
- Enter any number of students (validated, 1 to 500)
- Rejects empty and duplicate student names
- Marks in three subjects: Python, Mathematics, AI/ML (only 0-100 accepted)
- Total and average calculation (no division-by-zero errors)
- Grades: A (90-100), B (80-89.99), C (70-79.99), D (60-69.99), F (below 60)
- Pass rule: at least 35 marks in every subject
- Individual student reports
- Class summary: total students, passed, failed, class average, top performer (highest total)
- Invalid input is re-prompted; Ctrl+C exits cleanly

## Technologies Used
- Python 3 (standard library only)

## Installation
1. Install Python 3 from https://www.python.org/downloads/
2. Download or copy this folder.
3. No packages are needed (standard library only).

## How to Run
```
cd student-grade-analyzer
python main.py
```

## Sample Output
```
=== Student Grade Analyzer ===

Enter the number of students: 2

--- Student 1 of 2 ---
Enter name of student 1: Asha
  Marks in Python (0-100): 95
  Marks in Mathematics (0-100): 101
  Marks must be between 0 and 100.
  Marks in Mathematics (0-100): 92
  Marks in AI/ML (0-100): 90

--- Student 2 of 2 ---
Enter name of student 2: Ravi
  Marks in Python (0-100): 35
  Marks in Mathematics (0-100): 34.9
  Marks in AI/ML (0-100): 35

========================================
Student Report: Asha
========================================
  Python      :  95.00
  Mathematics :  92.00
  AI/ML       :  90.00
----------------------------------------
  Total       : 277.00 / 300
  Average     :  92.33
  Grade       : A
  Result      : PASS

========================================
Student Report: Ravi
========================================
  Python      :  35.00
  Mathematics :  34.90
  AI/ML       :  35.00
----------------------------------------
  Total       : 104.90 / 300
  Average     :  34.97
  Grade       : F
  Result      : FAIL

========================================
Class Summary
========================================
  Total students : 2
  Passed         : 1
  Failed         : 1
  Class average  : 63.65
  Top performer  : Asha (Total: 277.00, Average: 92.33)
```

## Project Structure
```
student-grade-analyzer/
â”œâ”€â”€ main.py            # All program code
â”œâ”€â”€ README.md          # This file
â”œâ”€â”€ requirements.txt   # No dependencies
â””â”€â”€ .gitignore         # Files Git should ignore
```
