# Student Grade Management System

**Course:** ELEC 4 – Python Programming (Term Project, Option A)  
**Group / Members:** Eldrian S. Aspa, Nicollette A. Lasquite, Mikyla A. Lanorio, Archie P. Sarmiento, Tristan Jay D.G. Bugarin, Jeoff Austine S. Iglesias  
**Section:** BSIT WMT 4-2

## Overview

The Student Grade Management System is a simple web application built using Flask. It allows users to add student names and scores, calculate their average grades, and check whether they passed or failed.

The system also allows users to remove a student or clear all student records.

## Minimum Features

- Add a student with at least two scores.
- Enter a third score if needed.
- Calculate the student's average score.
- Display the student's average and Pass/Fail status.
- Use 75 as the passing grade.
- Check for blank names and invalid scores.
- Accept scores only from 0 to 100.
- Remove a student from the list.
- Clear all student records.

## Project Structure

```text
Student Grade Management System/
│
├── app.py
├── models.py
├── test_models.py
├── test_app.py
├── README.md
├── STEPS.md
├── TEST_EVIDENCE.md
│
├── templates/
│   ├── base.html
│   └── index.html
│
├── static/
│   └── style.css
│
└── .gitignore
```

## Setup and run (Windows / VS Code)
```
py -m venv .venv
.venv\Scripts\activate
python -m pip install flask
python app.py
```
Open http://127.0.0.1:5000. (Git Bash: `source .venv/Scripts/activate`.)

## How to Use

1. Enter the student's name.
2. Enter at least two scores. A third score is optional.
3. Click the Add Student button.
4. The system will calculate the average and display the student's Pass/Fail status.
5. Click Remove to delete a student record.
6. Click Clear All to remove all student records.

## Tests
```
python -m unittest -v      # runs test_models.py and test_app.py
```
| # | Case | Expected |
|---|------|----------|
| 1 | 80 and 90 | Average 85, Pass |
| 2 | Score 105 | Rejected|
| 3 | Blank name | Rejected |
| 4 | Score "abc" | Rejected |
| 5 | Averages 75 and 74.99 | Pass / Fail |
| 6 | Only one score | Rejected |
| 7 | Score -1 | Rejected |
| 8 | Score "nan" | Rejected |

## Limitations
- Data is stored **in memory only** and resets when the server restarts.
- No login, database, or multi-user support.
- `debug=True` is for local development only.

## Contributors
- Mikyla A. Lanorio (mikyla25) – Project setup, Core Functionality, System Testing
- Nicollette A. Lasquite (nicollettel11) - UI design, CSS styling, Responsive Layout, System Testing
- Eldrian S. Aspa (yoboigin) - Quality Assurance (QA), System Testing, and Live Demonstration