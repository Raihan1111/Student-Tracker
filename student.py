class Student:

  def __init__(self,student_ID, name, course, python, sql, statistics):
    self.student_ID = student_ID
    self.name = name
    self.course = course
    self.python = python
    self.sql = sql
    self.statistics = statistics

  def total_marks(self):
    return self.python + self.sql + self.statistics

  def percentage(self):
    return self.total_marks()/3

  def grade(self):

    percentage = self.percentage()

    if percentage >= 90:
      return "A"

    elif percentage >= 80:
      return "B"

    elif percentage >= 70:
      return "C"

    elif percentage >= 40:
      return "D"

    else:
      return "Fail"

  def result(self):

    if(self.python >= 40 and self.sql >=40 and self.statistics >=40):
      
      return "Pass"

    else:
      return "Fail"
  
  def update(self):
    print("\nSelect subjects to update")
    print("1.Python")
    print("2.SQL")
    print("3. Statistics")

    while True:
      choice = input("Enter the choice: ")

      if choice in ["1","2","3"]:
        break
      else:
        print("Invalid Choice")

    while True:
      try:
        new_marks = float(input("Enter the new marks: "))

        if new_marks < 0 or new_marks > 100:
          print("Invalid Marks")
        else:
          break

      except ValueError:
        print("Enter a valid value.")

    if choice == "1":
      self.python = new_marks
      print("Python marks updated succesfully.")
    
    elif choice == "2":
      self.sql = new_marks
      print("SQL marks updated successfully.")

    elif choice == "3":
      self.statistics = new_marks
      print("Statistics marks updated.")

class PerformanceStudent(Student):
  def __init__(self, student_ID, name, course, python, sql, statistics,attendance):
    super().__init__(student_ID, name, course, python, sql, statistics)

    self.attendance = attendance

  def assessment_eligibility(self):

    if self.attendance >= 75:
      return "Eligible for assesment"

    else:
      return "Not Eligible for assesment"

def get_choice(message, valid_choices):

  while True:

    choice = input(message).strip()

    if choice in valid_choices:
      return choice

    print("Invalid choice Try again.")

def get_valid_marks(message):

  while True:

    try:
      marks = float(input(message))

      if 0 <= marks <= 100:
        return marks

      print("Marks must be between 0 and 100.")

    except ValueError:
      print("Please enter a valid number.")

def get_valid_attendance(message):

  while True:

    try:
      attendance = float(input(message))

      if 0 <= attendance <= 100:
        return attendance

      print("Attendance must be between 0 and 100.")

    except ValueError:
      print("Please enter a valid number.")

def get_student_id(message):

    while True:

        try:
            student_ID = int(input(message))

            if student_ID > 0:
                return student_ID

            print("Student ID must be positive.")

        except ValueError:
          print("Please enter a valid numeric ID.")


def display_student(student):

   print("\n--------------------------------------")
   print("Student ID:", student.student_ID)
   print("Name:", student.name)
   print("Course:", student.course)
   print("Python:", student.python)
   print("SQL:", student.sql)
   print("Statistics:", student.statistics)
   print("Total Marks:", student.total_marks())
   print("Percentage:", round(student.percentage(), 2), "%")
   print("Grade:", student.grade())
   print("Result:", student.result())
   print("Attendance:", student.attendance, "%")
   print("Assessment Eligibility:",student.assessment_eligibility())
   print("--------------------------------------")

def add_student(students):

  student_ID = get_student_id("Enter Student ID: ")

  for student in students:

    if student.student_ID == student_ID:
      print("This Student ID already exists.")
      return

  name = input("Enter student name: ").strip()

  while not name:
    print("Name cannot be empty.")
    name = input("Enter student name: ").strip()

  course = input("Enter course name: ").strip()

  while not course:
    print("Course cannot be empty.")
    course = input("Enter course name: ").strip()

  python = get_valid_marks("Enter Python marks: ")
  sql = get_valid_marks("Enter SQL marks: ")
  statistics = get_valid_marks("Enter Statistics marks: ")

  attendance = get_valid_attendance("Enter attendance percentage: ")

  student = PerformanceStudent(student_ID,name,course,python,sql,statistics,attendance)

  students.append(student)

  print("Student added successfully!")

def view_all_students(students):

  if not students:
    print("No student records available.")
    return

  for student in students:
    display_student(student)

def search_student(students):

  if not students:
    print("No student records available.")
    return

  search_ID = get_student_id("Enter Student ID: ")
  for student in students:
    if student.student_ID == search_ID:
      print("Student found")
      display_student(student)
      return

  print("Student not found")

def update_student(students):

  if not students:
      print("No student records available.")
      return
  
  search_ID = get_student_id("Enter Student ID: ")
  for student in students:
    if student.student_ID == search_ID:
      student.update()
      return
  
  print("Student not found")

def individual_result(students):

  if not students:
    print("No student records available.")
    return
    
  search_ID = get_student_id("Enter Student ID: ")
  for student in students:
    if student.student_ID == search_ID:

      print("\n========== INDIVIDUAL RESULT ==========")
      print("Name:", student.name)
      print("Student ID:", student.student_ID)
      print("Total Marks:", student.total_marks())
      print("Percentage:", round(student.percentage(), 2), "%")
      print("Grade:", student.grade())
      print("Final Result:", student.result())
      print("Attendance:", student.attendance, "%")
      print("Assessment:", student.assessment_eligibility())

      return

  print("Student not found.")


def class_summary(students):

    if not students:
        print("No student records available.")
        return

    total_students = len(students)

    total_percentage = sum(
        student.percentage() for student in students
    )

    class_average = total_percentage / total_students

    passed = sum(
        1 for student in students
        if student.result() == "Pass"
    )

    failed = total_students - passed

    eligible = sum(
        1 for student in students
        if student.assessment_eligibility() == "Eligible"
    )

    topper = max(
        students,
        key=lambda student: student.percentage()
    )

    print("\n========== CLASS SUMMARY ==========")
    print("Total Students:", total_students)
    print("Students Passed:", passed)
    print("Students Failed:", failed)
    print("Assessment Eligible:", eligible)
    print("Class Average:", round(class_average, 2), "%")
    print("Topper:", topper.name)
    print("Topper ID:", topper.student_ID)
    print("Topper Percentage:", round(topper.percentage(), 2), "%")


def save_reports(students):

  if not students:
    print("No student records to save.")
    return

  try:

    with open("student_report.txt", "w") as file:

      file.write("STUDENT PERFORMANCE REPORT")

      for student in students:

        file.write(f"Student ID: {student.student_ID}\n")
        file.write(f"Name: {student.name}\n")
        file.write(f"Course: {student.course}\n")
        file.write(f"Python: {student.python}\n")
        file.write(f"SQL: {student.sql}\n")
        file.write(f"Statistics: {student.statistics}\n")
        file.write(f"Total Marks: {student.total_marks()}\n")
        file.write(f"Percentage: {student.percentage():.2f}%\n")
        file.write(f"Grade: {student.grade()}\n")
        file.write(f"Result: {student.result()}\n")
        file.write(f"Attendance: {student.attendance}%\n")
        file.write("Assessment Eligibility: "f"{student.assessment_eligibility()}\n")

        print("All student reports saved to student_report.txt")

  except OSError as error:
    print("Error saving report: ",error)


students = []

while True:

  print("1. Add Student")
  print("2. View All Students")
  print("3. Search Student by ID")
  print("4. Update Student Marks")
  print("5. View Individual Result")
  print("6. View Class Summary")
  print("7. Save Reports to File")
  print("8. Exit")

  choice = get_choice("Enter your choice: ", ["1", "2","3","4","5","6","7","8"])

  if choice == "1":

    add_student(students)

  elif choice == "2":
    view_all_students(students)

  elif choice == "3":
    search_student(students)

  elif choice == "4":
    update_student(students)

  elif choice == "5":
    individual_result(students)

  elif choice == "6":
    class_summary(students)

  elif choice == "7":
    save_reports(students)

  elif choice == "8":
    print("Thank you for using Student Performance Tracker!")
    break

