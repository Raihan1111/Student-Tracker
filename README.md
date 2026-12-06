# Student Performance Tracker

## Project Description

The Student Performance Tracker is a menu-driven Python application for
managing student academic records. It allows users to add students, view
reports, search by student ID, update marks, view individual results,
generate a class summary, and save reports to a text file.

## Features

-   Add student records with ID, name, course, subject marks, and
    attendance.
-   View all student reports.
-   Search for a student by ID.
-   Update Python, SQL, or Statistics marks.
-   View an individual student's result.
-   Calculate a class summary, including pass/fail counts, attendance
    eligibility, class average, and topper.
-   Save student reports to `student_report.txt`.
-   Validate marks and attendance (0--100) and handle invalid numeric
    input.

## Technologies and Concepts

-   Python 3
-   Object-Oriented Programming (classes and objects)
-   Inheritance (`PerformanceStudent` inherits from `Student`)
-   Functions and lists
-   Input validation and exception handling
-   Text-file handling

## Requirements

-   Python 3 installed
-   No external Python packages are required

## How to Run

1.  Save the program as `student_performance_tracker.py`.

2.  Open Command Prompt or a terminal in the folder containing the file.

3.  Run:

    ``` bash
    python student_performance_tracker.py
    ```

    On Windows, you can also use:

    ``` bash
    py student_performance_tracker.py
    ```

4.  Choose an option from the menu and follow the prompts.

## Menu Options

1.  Add Student
2.  View All Students
3.  Search Student by ID
4.  Update Student Marks
5.  View Individual Result
6.  View Class Summary
7.  Save Reports to File
8.  Exit

## Grading and Eligibility Rules

  Percentage   Grade
  ------------ -------------------
  90--100      A
  80--89.99    B
  70--79.99    C
  40--69.99    D
  Below 40     Needs Improvement

A student passes only if each of the three subject marks is at least 40.
Assessment eligibility requires attendance of at least 75%.

## Output File

Choosing **Save Reports to File** creates or overwrites
`student_report.txt` in the current working directory. The file contains
the student details, marks, total, percentage, grade, result,
attendance, and assessment eligibility.

**Note:** Student records are held in memory while the program runs. The
text file stores a report, but the current program does not reload
student records from that file when restarted.
