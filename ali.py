
# ---------------- Base class (Milestones 1 & 3) ----------------

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []

    def get_grades(self):
        return self.__grades

    def add_grades(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Invalid grade:", grade, "- must be between 0 and 100")

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):
        avg = self.calculate_average()

        if avg >= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"

    def display_info(self):
        print("Name:", self.name)
        print("ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average:", round(self.calculate_average(), 2))


# ---------------- Child classes (Milestone 4) ----------------

class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major

    def display_info(self):
        print("--- Undergraduate Student ---")
        super().display_info()
        print("Major:", self.major)


class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self):
        print("--- Graduate Student ---")
        super().display_info()
        print("Program:", self.program_title)


# =================== MILESTONE 6 - SORTING ===================

def Grades_sort(students):
    n = len(students)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                students[j], students[j + 1] = students[j + 1], students[j]

    return students


# =================== MILESTONE 7 - SAVE STUDENTS ===================

def save_students(students, filename="students.txt"):
    with open(filename, "w") as file:

        for student in students:
            if isinstance(student, UndergraduateStudent):
                student_type = "Undergraduate"
                extra = student.major
            else:
                student_type = "Graduate"
                extra = student.program_title

            grades = ""

            for grade in student.get_grades():
                grades = grades + str(grade) + ","

            file.write(student_type + "|")
            file.write(student.name + "|")
            file.write(str(student.student_id) + "|")
            file.write(extra + "|")
            file.write(grades + "\n")

    print("Students saved successfully")


# =================== MILESTONE 7 - READ STUDENTS ===================

def read_students(filename="students.txt"):

    students = []

    try:
        with open(filename, "r") as file:

            for line in file:
                parts = line.strip().split("|")

                student_type = parts[0]
                name = parts[1]
                student_id = int(parts[2])
                extra = parts[3]
                grades_text = parts[4]

                if student_type == "Undergraduate":
                    student = UndergraduateStudent(name, student_id, extra)
                else:
                    student = GraduateStudent(name, student_id, extra)

                grades = grades_text.split(",")

                for grade in grades:
                    if grade != "":
                        student.add_grades(float(grade))

                students.append(student)

    except FileNotFoundError:
        print(filename, "does not exist")

    return students



def main():
    students = []

    while True:
        print("\n===== Student Management System =====")
        print("1. Add a student")
        print("2. Enter grades")
        print("3. Save students")
        print("4. Retrieve students")
        print("5. Display all students")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            student_id = int(input("Enter student ID: "))

            print("1. Undergraduate")
            print("2. Graduate")

            student_type = input("Choose student type: ")

            if student_type == "1":
                major = input("Enter major: ")
                student = UndergraduateStudent(name, student_id, major)

            elif student_type == "2":
                program = input("Enter program title: ")
                student = GraduateStudent(name, student_id, program)

            else:
                print("Invalid student type")
                continue

            students.append(student)
            print("Student added successfully")

        elif choice == "2":
            student_id = int(input("Enter student ID: "))

            found = False

            for student in students:
                if student.student_id == student_id:
                    grade = float(input("Enter grade: "))
                    student.add_grades(grade)
                    found = True
                    break

            if not found:
                print("Student not found")

        elif choice == "3":
            save_students(students)

        elif choice == "4":
            students = read_students()

        elif choice == "5":
            for student in students:
                student.display_info()
                print("Letter Grade:", student.calculate_grade())

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()


