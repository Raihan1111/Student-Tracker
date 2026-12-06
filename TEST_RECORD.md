# Student Performance Tracker --- Test Record

## Test Environment

-   Application: Student Performance Tracker
-   Language: Python 3
-   Testing method: Manual testing
-   Test data: Five sample student records

> **Recording note:** The outputs below are expected sample outcomes
> based on the supplied program logic. Mark a test as PASS only after
> running it and confirming the result on your computer.

## Sample Student Data

     ID Name      Python   SQL   Statistics   Attendance
  ----- ------- -------- ----- ------------ ------------
    101 Rahul         85    90           80           82
    102 Amit          75    80           85           90
    103 Priya         95    92           98           88
    104 Sneha         65    70           35           72
    105 Rohan         88    84           90           95

## Test Cases

### TC-01 --- Add a valid student

**Sample input**

``` text
Student ID: 101
Name: Rahul
Course: Data Science
Python: 85
SQL: 90
Statistics: 80
Attendance: 82
```

**Expected output**

``` text
Student added successfully!
```

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-02 --- Reject a duplicate student ID

**Sample input**

``` text
Student ID: 101
```

(Enter this ID again after student 101 has already been added.)

**Expected output**

``` text
This Student ID already exists.
```

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-03 --- Reject marks above the allowed range

**Sample input**

``` text
Python marks: 120
```

**Expected output**

``` text
Marks must be between 0 and 100.
```

The program should prompt for the marks again.

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-04 --- Reject non-numeric marks

**Sample input**

``` text
SQL marks: abc
```

**Expected output**

``` text
Please enter a valid number.
```

The program should prompt for the marks again.

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-05 --- Student fails one subject

**Sample student**

``` text
ID: 104
Name: Sneha
Python: 65
SQL: 70
Statistics: 35
Attendance: 72
```

**Expected output**

``` text
Total Marks: 170
Percentage: 56.67%
Grade: D
Result: Fail
Assessment Eligibility: Not Eligible
```

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-06 --- Student has attendance below 75%

**Sample student**

``` text
Name: Sneha
Attendance: 72
```

**Expected output**

``` text
Assessment Eligibility: Not Eligible
```

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-07 --- Search for an existing student

**Sample input**

``` text
Student ID: 103
```

**Expected output**

``` text
Student found
Name: Priya
Course: Data Science
```

The student's full report should also be displayed.

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-08 --- Search for a student who does not exist

**Sample input**

``` text
Student ID: 999
```

**Expected output**

``` text
Student not found.
```

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-09 --- Update a student's marks

**Sample input**

``` text
Student ID: 101
Subject: Python
New marks: 95
```

**Expected output**

``` text
Python marks updated successfully.
```

When Rahul's report is viewed again, Python marks should be 95 and the
percentage should be recalculated.

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-10 --- View the class summary

Use the five sample students in the table above, before changing any
marks.

**Expected output**

``` text
Total Students: 5
Students Passed: 4
Students Failed: 1
Assessment Eligible: 4
Class Average: 80.80%
Topper: Priya
Topper ID: 103
Topper Percentage: 95.0%
```

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-11 --- Save reports to a text file

**Sample action**

Choose menu option 7.

**Expected output**

``` text
All student reports saved to student_report.txt
```

Check that `student_report.txt` exists and contains the student reports.

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

### TC-12 --- Exit the application

**Sample input**

``` text
8
```

**Expected output**

``` text
Thank you for using Student Performance Tracker!
```

**Observed output:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Status:** Not yet verified

## Test Summary

  Item                                         Count
  ------------------ -------------------------------
  Total test cases                                12
  Passed               To be completed after testing
  Failed               To be completed after testing
  Not yet verified                                12

## Notes

-   Record the actual output observed on your computer in each test
    case.
-   Change the status to **PASS** or **FAIL** after executing the test.
-   The class-summary figures above assume the five sample records have
    been entered and no marks have been updated.
-   The program stores records in memory during execution. Saving a text
    report does not automatically reload those records after the program
    is restarted.
