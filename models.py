
PASSING_THRESHOLD = 75.0   # average >= 75 -> Pass
MIN_SCORE = 0.0
MAX_SCORE = 100.0
MIN_SCORES_REQUIRED = 2


class ValidationError(ValueError):
    """Raised with a readable message when user input is invalid."""


class Student:
    """A student with a name and a list of assessment scores."""

    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def calculate_average(self):
        """Final average = sum of scores / number of scores."""
        return sum(self.scores) / len(self.scores)

    def get_status(self):
        """Pass if average >= PASSING_THRESHOLD, otherwise Fail."""
        return "Pass" if self.calculate_average() >= PASSING_THRESHOLD else "Fail"


class GradeBook:
    """Holds students in memory and validates input before adding them."""

    def __init__(self):
        self.students = []

    @staticmethod
    def parse_score(raw, label="Score"):
        raw = (raw or "").strip()
        try:
            value = float(raw)
        except ValueError:
            raise ValidationError(f"{label} must be a number (got '{raw}').")
        if value != value or value in (float("inf"), float("-inf")):
            raise ValidationError(f"{label} must be a finite number.")
        if not MIN_SCORE <= value <= MAX_SCORE:
            raise ValidationError(
                f"{label} must be between {MIN_SCORE:g} and {MAX_SCORE:g} (got {raw})."
            )
        return value

    def add_student(self, name, raw_scores):
        """Validate and add a student. raw_scores: list of strings.
        Blank entries are skipped, but at least two scores are required."""
        name = (name or "").strip()
        if not name:
            raise ValidationError("Student name cannot be blank.")
        scores = []
        for i, raw in enumerate(raw_scores, start=1):
            if (raw or "").strip() == "":
                continue
            scores.append(self.parse_score(raw, f"Score {i}"))
        if len(scores) < MIN_SCORES_REQUIRED:
            raise ValidationError(
                f"Please enter at least {MIN_SCORES_REQUIRED} assessment scores."
            )
        student = Student(name, scores)
        self.students.append(student)
        return student

    def remove_student(self, index):
        if not 0 <= index < len(self.students):
            raise ValidationError("Student not found.")
        return self.students.pop(index)

    def reset(self):
        self.students.clear()
