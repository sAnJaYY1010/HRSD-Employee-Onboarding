from flask import Flask, render_template, request, redirect, session, flash
import sqlite3
from sqlite3 import IntegrityError

app = Flask(__name__)
app.secret_key = "secret123"

def get_db():
    return sqlite3.connect("database.db")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        db = get_db()
        admin = db.execute(
            "SELECT * FROM admin WHERE username=? AND password=?",
            (u, p)
        ).fetchone()
        db.close()

        if admin:
            session["admin"] = u
            return redirect("/dashboard")
        else:
            flash("Invalid login credentials")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect("/")

@app.route("/dashboard")
def dashboard():
    if "admin" not in session:
        return redirect("/")

    db = get_db()
    employees = db.execute("SELECT * FROM employee").fetchall()
    db.close()

    return render_template("dashboard.html", employees=employees)

@app.route("/onboarding", methods=["GET", "POST"])
def onboarding():
    if "admin" not in session:
        return redirect("/")

    if request.method == "POST":
        data = (
            request.form["emp_id"],
            request.form["name"],
            request.form["email"],
            request.form["phone"],
            request.form["dept"],
            request.form["designation"],
            request.form["date"]
        )

        try:
            db = get_db()
            db.execute("INSERT INTO employee VALUES (?,?,?,?,?,?,?)", data)
            db.commit()
            db.close()
            flash("Employee added successfully")
            return redirect("/dashboard")

        except IntegrityError:
            flash("Employee ID already exists. Please use a different ID.")
            return redirect("/onboarding")

    return render_template("onboarding.html")


@app.route("/view/<emp_id>")
def view(emp_id):
    if "admin" not in session:
        return redirect("/")

    db = get_db()
    emp = db.execute(
        "SELECT * FROM employee WHERE emp_id=?",
        (emp_id,)
    ).fetchone()
    db.close()

    return render_template("view_employee.html", emp=emp)

if __name__ == "__main__":
    app.run(debug=True)
