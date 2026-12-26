import unittest

from student_grade import get_grade


class GetGradeTest(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(get_grade(80), "A+")
        self.assertEqual(get_grade(70), "A")
        self.assertEqual(get_grade(60), "A-")
        self.assertEqual(get_grade(50), "B")
        self.assertEqual(get_grade(40), "C")
        self.assertEqual(get_grade(39), "F")

    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            get_grade(101)
        with self.assertRaises(ValueError):
            get_grade(-1)
        with self.assertRaises(ValueError):
            get_grade(float("nan"))


if __name__ == "__main__":
    unittest.main()
