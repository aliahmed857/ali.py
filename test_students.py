import unittest
import os

from ali import Student
from ali import UndergraduateStudent
from ali import GraduateStudent
from ali import save_students
from ali import read_students


class TestStudent(unittest.TestCase):

    
    def test_calculate_average(self):
        student = Student("Ali", 123)

        student.add_grades(80)
        student.add_grades(90)
        student.add_grades(100)

        self.assertEqual(student.calculate_average(), 90)


    
    def test_invalid_grades(self):
        student = Student("Ali", 123)

        student.add_grades(-1)
        student.add_grades(101)

        self.assertEqual(student.get_grades(), [])

        student.add_grades(0)
        student.add_grades(100)

        self.assertEqual(student.get_grades(), [0, 100])


    
    def test_no_grades(self):
        student = Student("Ali", 123)

        self.assertEqual(student.calculate_average(), 0)


    
    def test_read_students(self):
        student1 = UndergraduateStudent("Ali", 123, "Engineering")
        student2 = GraduateStudent("Ahmed", 1123, "Master's Degree")

        student1.add_grades(80)
        student1.add_grades(90)

        student2.add_grades(70)
        student2.add_grades(100)

        students = [student1, student2]

        save_students(students, "test_students.txt")

        saved_students = read_students("test_students.txt")

        self.assertEqual(len(saved_students), 2)

        self.assertEqual(saved_students[0].name, "Ali")
        self.assertEqual(saved_students[0].get_grades(), [80.0, 90.0])

        self.assertEqual(saved_students[1].name, "Ahmed")
        self.assertEqual(saved_students[1].get_grades(), [70.0, 100.0])


    
    def test_missing_file(self):
        filename = "missing_students.txt"

        if os.path.exists(filename):
            os.remove(filename)

        students = read_students(filename)

        self.assertEqual(students, [])


if __name__ == "__main__":
    unittest.main()
