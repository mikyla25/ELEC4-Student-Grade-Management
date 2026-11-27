from flask import Flask, render_template, request, redirect, url_for, flash

from models import GradeBook, ValidationError, PASSING_THRESHOLD, MAX_SCORE

app = Flask(__name__)
app.secret_key = "dev-only-change-me"   # needed for flash(); not a real secret

gradebook = GradeBook()   # in-memory data: resets when the server restarts


@app.route("/", methods=["GET"])
def index():
    return render_template(
        "index.html",
        students=gradebook.students,
        threshold=PASSING_THRESHOLD,
        max_score=MAX_SCORE,
    )


@app.route("/add", methods=["POST"])
def add():
    scores = [request.form.get(f"score{i}", "") for i in (1, 2, 3)]
    try:
        student = gradebook.add_student(request.form.get("name", ""), scores)
        flash(f"Added {student.name}.", "success")
    except ValidationError as err:
        flash(str(err), "error")
    return redirect(url_for("index"))   # POST/Redirect/GET


@app.route("/remove/<int:index>", methods=["POST"])
def remove(index):
    try:
        student = gradebook.remove_student(index)
        flash(f"Removed {student.name}.", "success")
    except ValidationError as err:
        flash(str(err), "error")
    return redirect(url_for("index"))


@app.route("/reset", methods=["POST"])
def reset():
    gradebook.reset()
    flash("All records cleared.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
