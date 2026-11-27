"""Route-level tests using Flask's test client."""
import unittest
import app as app_module


class TestRoutes(unittest.TestCase):
    def setUp(self):
        app_module.gradebook.reset()
        self.client = app_module.app.test_client()

    def page(self):
        return self.client.get("/").get_data(as_text=True)

    def test_valid_student_shows_average_and_pass(self):
        self.client.post("/add", data={"name": "Ana", "score1": "80", "score2": "90"})
        html = self.page()
        self.assertIn("Ana", html)
        self.assertIn("85.00", html)
        self.assertIn("Pass", html)

    def test_score_105_shows_readable_error(self):
        self.client.post("/add", data={"name": "Ben", "score1": "105", "score2": "90"})
        html = self.page()
        self.assertIn("must be between 0 and 100", html)
        self.assertNotIn("Ben", html.split("Students (")[1])

    def test_blank_name_error(self):
        self.client.post("/add", data={"name": "", "score1": "80", "score2": "90"})
        self.assertIn("name cannot be blank", self.page())

    def test_remove_and_reset(self):
        self.client.post("/add", data={"name": "Cy", "score1": "60", "score2": "70"})
        self.client.post("/remove/0")
        self.assertIn("Students (0)", self.page())
        self.client.post("/add", data={"name": "Di", "score1": "60", "score2": "70"})
        self.client.post("/reset")
        self.assertIn("Students (0)", self.page())


if __name__ == "__main__":
    unittest.main()
