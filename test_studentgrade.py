import unittest
from student_grade import calculate_grade

class TestStudentGrade(unittest.TestCase):

    def test_s(self):
        self.assertEqual(calculate_grade(95), "S")

    def test_a(self):
        self.assertEqual(calculate_grade(85), "A")

    def test_b(self):
        self.assertEqual(calculate_grade(70), "B")

    def test_c(self):
        self.assertEqual(calculate_grade(55), "C")

    def test_d(self):
        self.assertEqual(calculate_grade(45), "D")

    def test_f(self):
        self.assertEqual(calculate_grade(30), "F")

if __name__ == "__main__":
    unittest.main()
