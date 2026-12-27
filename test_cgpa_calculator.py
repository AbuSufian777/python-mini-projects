import unittest

from cgpa_calculator import calculate_cgpa, grade_to_point


class TestCgpaCalculator(unittest.TestCase):
    def test_grade_to_point(self):
        self.assertEqual(grade_to_point("A"), 4.0)
        self.assertEqual(grade_to_point("a-"), 3.7)
        self.assertEqual(grade_to_point("F"), 0.0)
        self.assertEqual(grade_to_point(3.5), 3.5)

    def test_credit_weighted_cgpa(self):
        courses = [
            {"name": "Math", "credit": 3, "grade": "A"},
            {"name": "English", "credit": 1, "grade": "C"},
        ]
        self.assertEqual(calculate_cgpa(courses), 3.5)

    def test_same_credit_cgpa(self):
        courses = [
            {"name": "Math", "credit": 3, "grade": "A"},
            {"name": "Programming", "credit": 3, "grade": "A-"},
            {"name": "English", "credit": 3, "grade": "B+"},
        ]
        self.assertEqual(calculate_cgpa(courses), 3.67)

    def test_numeric_grade(self):
        courses = [{"name": "Math", "credit": 2, "grade": 3.0}]
        self.assertEqual(calculate_cgpa(courses), 3.0)

    def test_empty_courses(self):
        with self.assertRaises(ValueError):
            calculate_cgpa([])

    def test_invalid_credit(self):
        with self.assertRaises(ValueError):
            calculate_cgpa([{"name": "Math", "credit": 0, "grade": "A"}])
        with self.assertRaises(ValueError):
            calculate_cgpa([{"name": "Math", "credit": -1, "grade": "A"}])

    def test_invalid_grade(self):
        with self.assertRaises(ValueError):
            grade_to_point("Z")
        with self.assertRaises(ValueError):
            grade_to_point(4.5)
        with self.assertRaises(ValueError):
            calculate_cgpa([{"name": "Math", "credit": 3, "grade": None}])

    def test_nan_grade_and_credit(self):
        with self.assertRaises(ValueError):
            grade_to_point(float("nan"))
        with self.assertRaises(ValueError):
            calculate_cgpa([{"name": "Math", "credit": float("nan"), "grade": "A"}])
        with self.assertRaises(ValueError):
            calculate_cgpa([{"name": "Math", "credit": float("inf"), "grade": "A"}])

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            calculate_cgpa([{"name": "  ", "credit": 3, "grade": "A"}])


if __name__ == "__main__":
    unittest.main()
