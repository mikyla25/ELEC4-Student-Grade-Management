import unittest
from models import GradeBook, ValidationError


class TestGradeBook(unittest.TestCase):
    def setUp(self):
        self.gb = GradeBook()

    def test_1_average_80_90_is_85(self):
        s = self.gb.add_student("Ana", ["80", "90"])
        self.assertEqual(s.calculate_average(), 85)
        self.assertEqual(s.get_status(), "Pass")

    def test_2_score_105_rejected(self):
        with self.assertRaises(ValidationError) as cm:
            self.gb.add_student("Ben", ["105", "90"])
        self.assertIn("between", str(cm.exception))

    def test_3_blank_name_rejected(self):
        with self.assertRaises(ValidationError):
            self.gb.add_student("   ", ["80", "90"])

    def test_4_nonnumeric_score_rejected(self):
        with self.assertRaises(ValidationError):
            self.gb.add_student("Cy", ["abc", "90"])

    def test_5_boundary_75_passes_74_99_fails(self):
        self.assertEqual(self.gb.add_student("D", ["75", "75"]).get_status(), "Pass")
        self.assertEqual(self.gb.add_student("E", ["74", "75.98"]).get_status(), "Fail")

    def test_6_fewer_than_two_scores_rejected(self):
        with self.assertRaises(ValidationError):
            self.gb.add_student("Flo", ["80", ""])

    def test_7_negative_score_rejected(self):
        with self.assertRaises(ValidationError):
            self.gb.add_student("Gus", ["-1", "90"])

    def test_8_nan_rejected(self):
        with self.assertRaises(ValidationError):
            self.gb.add_student("Hal", ["nan", "90"])


if __name__ == "__main__":
    unittest.main()
