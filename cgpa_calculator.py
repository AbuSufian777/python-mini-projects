import math


GRADE_POINTS = {
    "A+": 4.0,
    "A": 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B": 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C": 2.0,
    "C-": 1.7,
    "D+": 1.3,
    "D": 1.0,
    "F": 0.0,
}


def grade_to_point(grade):
    if isinstance(grade, bool):
        raise ValueError("grade must be a letter grade or a number")
    if isinstance(grade, (int, float)):
        point = float(grade)
        if not math.isfinite(point) or point < 0.0 or point > 4.0:
            raise ValueError("grade point must be between 0.0 and 4.0")
        return point

    if not isinstance(grade, str):
        raise ValueError("grade must be a letter grade or a number")

    key = grade.strip().upper()
    if key not in GRADE_POINTS:
        raise ValueError("unknown grade: " + grade)
    return GRADE_POINTS[key]


def calculate_cgpa(courses):
    if not isinstance(courses, (list, tuple)):
        raise ValueError("courses must be a list")
    if not courses:
        raise ValueError("at least one course is needed")

    total_credit = 0.0
    total_point = 0.0

    for course in courses:
        if not isinstance(course, dict):
            raise ValueError("each course must be a dictionary")
        name = course.get("name", "")
        credit = course.get("credit")
        grade = course.get("grade")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("course name cannot be empty")
        if not isinstance(credit, (int, float)) or isinstance(credit, bool):
            raise ValueError("credit must be a number for " + name)
        if not math.isfinite(credit) or credit <= 0:
            raise ValueError("credit must be greater than 0 for " + name)
        if grade is None:
            raise ValueError("grade is missing for " + name)

        point = grade_to_point(grade)
        total_credit = total_credit + float(credit)
        total_point = total_point + point * float(credit)

    if total_credit == 0:
        raise ValueError("total credit cannot be 0")

    return round(total_point / total_credit, 2)


def main():
    courses = [
        {"name": "Discrete Mathematics", "credit": 3, "grade": "A"},
        {"name": "Structured Programming", "credit": 3, "grade": "A-"},
        {"name": "English II", "credit": 3, "grade": "B+"},
    ]

    cgpa = calculate_cgpa(courses)
    print("Courses:")
    for course in courses:
        print(course["name"], "-", course["credit"], "credits -", course["grade"])
    print("CGPA:", cgpa)


if __name__ == "__main__":
    main()
