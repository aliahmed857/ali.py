
# ---------------- Base class (Milestones 1 & 3) ----------------
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = [] # private: two underscores

    def get_grades(self):
        return self.__grades

    def add_grades(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Invalid grade:", grade, "- must be between 0 and 100")

    def calculate_average(self):
        if len(self.__grades) == 0: # avoid dividing by zero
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
        super().__init__(name, student_id) # reuse the parent constructor
        self.major = major

    def display_info(self): # overridden method
        print("--- Undergraduate Student ---")
        super().display_info()
        print("Major:", self.major)


class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self): # overridden method
        print("--- Graduate Student ---")
        super().display_info()
        print("Program:", self.program_title)


# =================== MILESTONE 5 - YOUR CODE ===================

undergraduatestudent1= UndergraduateStudent("Ali Ahmed", 2501123, "Electrical Engineering")
graduatestudent1= GraduateStudent("Ali Farag", 1123, "Master's in Electrical Engineering")

undergraduatestudent1.add_grades(90)
undergraduatestudent1.add_grades(95)
undergraduatestudent1.add_grades(85)

graduatestudent1.add_grades(90)
graduatestudent1.add_grades(80)
graduatestudent1.add_grades(85)

print("Undergraduate Student Information:")
undergraduatestudent1.display_info()

print("Graduate Student Information:")
graduatestudent1.display_info()


