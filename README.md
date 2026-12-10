## 1. Student Management System.

- Student Management System is a simple python application to manage student's information and students’ grades for teachers.

- At end of the project the user will be able to:

- Recruit Undergraduate and Graduate students.

- Enter student's  grades.

- Check student's grades.

- Find the average grade of each student.

- Find the letter grade of each student.

- Display student’s information.

- Sort students according to their average grades.

- Write students records to a text file.

- View students records that have been saved.

- The Application has been programmed based on OOP (Object Oriented Programming) concepts such as classes, inheritance, encapsulation, methods.

## 2. Code Explanation.

### student class 

The `Student` class is the base class of the system

it stores:
- Student name.
- Student ID.
- Student grades.

Its main methods includes:

- `add_grades()`: add grades after check if the grades between 0 and 100.
- `get_grades()`: return student's grades.
- `calculate_average()`: calculate average of the student's grades.
- `calculate_grades()`: determin the letter grades based on average.
- `display_info()`: display student's information.

### UndergraduateStudent Class.

This class inherits from `Student` class.
It adds the student's major, for example EEE Engineering.

### GraduateStudent Class.

This class inherits from `Student` class, and add the graduate student's program title.

### Grades_sort Function.

Sorts students according to their average grades in ascending order.

### File Handling Function.
- `save_student()`: save student records in `students.txt`.
- `read_students()`: read saved student records from the text file.

### Interactive Menu.

The `main()` function makes an interactive menu that allows teachers to use the system through the terminal.


### 3. How to Run the Application.

- Should have Python 3 installed in computer.
- Files that has been downloaded/Cloned from Github into your project.

1)  Open a terminal.
2)  Navigate to the project folder.
3)  Type the following command:

python3 ali.py


### Main Menu.

The system display the following options:

1) Add student
2) Enter grades
3) Save students
4) Retrieve students
5) Display all students
6) Exit


## 4. Testing.
I tested the application with the testing framework of Python which is called `unittest`.

### Running the tests.

- Run this command : 

python -m unittest -v test_students

### Testing results.

Five Units Tests are run.

As : 

- Calculate the average grades.
- Rejecting the invalid grades (lower than 0 or more than 100).
- Handling students who has no grade.
- Handle the case of missing students data file.
- Saved the Student Records with Reading.

**Results:** ok 5 tests successfully.

## 5. Deployment Guide.

I deployed and tested the application in a Linux environment.
We use LabEx simulator to deploy the application in a Linux environment. 

Their information are saved in a text file named `students.txt`.
When the user clicks on the Save Students button, a file will be created or updated.

Previously saved student’s records can be loaded with the Retrieve Students option.

### 6. Conclusion.

The Student Managment System gives a simple way to manage student information and grades.

In this project, Object-Orianted Programming, inheritance, file handling, sorting algorithms, unit testing, and linux deployment were applied in a practical python application. 


- Git Hub Repositry Link: https://github.com/aliahmed857/ali.py.git 