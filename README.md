+# Student Management System

## 1. System Description

The Student Management System is a Python application designed to help teachers manage student information and academic grades.

The system allows users to:
- Add undergraduate and graduate students.
- Enter and validate student grades.
- Calculate the average grade for each student.
- Calculate the letter grade.
- Display student information.
- Sort students according to their average grades.
- Save student records to a text file.
- Retrieve previously saved student records.

The application uses Object-Oriented Programming concepts such as classes, inheritance, encapsulation, and methods.

## 2. Code Breakdown

### Student Class

The `Student` class is the base class of the system.

It stores:
- Student name.
- Student ID.
- Student grades.

Its main methods include:

- `add_grades()`: Adds a grade after checking that it is between 0 and 100.
- `get_grades()`: Returns the student's grades.
- `calculate_average()`: Calculates the average of the student's grades.
- `calculate_grade()`: Determines the letter grade based on the average.
- `display_info()`: Displays the student's information.

### UndergraduateStudent Class

This class inherits from the `Student` class.

It adds the student's major, such as Electrical Engineering.

### GraduateStudent Class

This class also inherits from the `Student` class.

It adds the graduate student's program title.

### Grades_sort Function

Sorts students according to their average grades in ascending order.

### File Handling Functions

- `save_students()`: Saves student records in `students.txt`.
- `read_students()`: Reads previously saved student records from the text file.

### Interactive Menu

The `main()` function provides an interactive menu that allows teachers to use the system through the terminal.

## 3. Usage Instructions

### Requirements

- Python 3 installed on the computer.
- The project files downloaded or cloned from GitHub.

### Running the Application

1. Open a terminal.
2. Navigate to the project folder.
3. Run the following command:


python3 ali.py 


### Main Menu

The application displays the following options:

1. Add a student
2. Enter grades
3. Save students
4. Retrieve students
5. Display all students
6. Exit



## 4. Testing

The application was tested using Python's built-in `unittest` framework.

### Running the Tests

Execute the following command:


python -m unittest -v test_students


### Testing Results

Five unit tests were executed successfully.

The tests cover:

- Calculating the average grade.
- Rejecting invalid grades (below 0 or above 100).
- Handling students without grades.
- Handling a missing student data file.
- Reading saved student records.

**Result:** All 5 tests passed successfully.


## 5. Deployment Instructions

The application was deployed and tested using a Linux environment through the LabEx simulator, which provides a Raspberry Pi/Linux-style terminal environment.



### Data Storage

Student information is stored in a text file named `students.txt`.

The file is created or updated when the user selects the Save Students option. Previously saved records can be loaded using the Retrieve Students option.

## 6. Conclusion

The Student Management System provides a simple way to manage student information and grades.

Through this project, Object-Oriented Programming, inheritance, file handling, sorting algorithms, unit testing, and Linux deployment were applied in a practical Python application.