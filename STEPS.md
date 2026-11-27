# Step-by-Step Implementation (Section 8 of the Term Project Guide)

## Step 1 – Choose the project and sketch the UI
Project: **Option A – Student Grade Management System**.

```
+--------------------------------------------------+
| Student Grade Management System                  |
+--------------------------------------------------+
| [ flash message: success / error ]               |
| Add student                                      |
|  Name [____________]                             |
|  Score 1 [___] Score 2 [___] Score 3 (opt) [___] |
|  [Add student]                                   |
+--------------------------------------------------+
| Students (n)                                     |
| # | Name | Scores | Average | Status | Remove    |
| [Clear all]                                      |
+--------------------------------------------------+
```
Routes: `GET /` (page), `POST /add`, `POST /remove/<index>`, `POST /reset`.

## Step 2 – Create the GitHub repository
```
git init
git add .gitignore README.md
git commit -m "Initial commit: README and .gitignore"
git branch -M main
git remote add origin https://github.com/<user>/ELEC4-Project-<Section>-Group<XX>.git
git push -u origin main
```

## Step 3 – Implement the classes and test them first
Write `models.py` (`Student`, `GradeBook`, `ValidationError`) and `test_models.py`.
```
python -m unittest test_models -v
git add models.py test_models.py
git commit -m "Add Student/GradeBook classes with validation and unit tests"
```

## Step 4 – Create the Flask app, templates, and a POST form
Create `app.py`, `templates/base.html`, `templates/index.html`. The form in
`index.html` posts to `/add`, handled by `add()` in `app.py`.
```
git add app.py templates
git commit -m "Add Flask routes and templates with add-student form"
```

## Step 5 – Display results with Jinja2
`index.html` uses `{% for s in students %}` and `{{ '%.2f'|format(s.calculate_average()) }}`
to show each student's scores, average, and Pass/Fail.

## Step 6 – Validation and friendly errors
`GradeBook.add_student()` raises `ValidationError`; `add()` catches it and uses
`flash()` so the user sees a message instead of a crash. Add `static/style.css` for readability.
```
git add static
git commit -m "Add styling and flash messages"
```

## Step 7 – Document how to run
See "Setup and run" in `README.md`:
```
py -m venv .venv
.venv\Scripts\activate
python -m pip install flask
python app.py
```

## Step 8 – Test valid, invalid, and boundary cases
```
python -m unittest -v
```
Then test manually in the browser and take screenshots. Results are in `TEST_EVIDENCE.md`.
```
git add test_app.py TEST_EVIDENCE.md
git commit -m "Add route tests and test evidence"
```

## Step 9 – Finalize README, commit, prepare the demo
Fill in group names and contributors in `README.md`, then:
```
git add .
git commit -m "Finalize README and documentation"
git push
```
Demo/explanation (Section 9): (1) `GradeBook.add_student()` / `Student.calculate_average()`,
(2) the `/add` route and `request.form`, (3) the `{% for %}` loop in `index.html`.
