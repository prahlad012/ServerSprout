from flask import Blueprint, render_template, request, redirect, url_for, flash, session

user_bp = Blueprint('user_bp', __name__)

# Dummy user data, actual app me database se fetch karna hoga
USERS = {"admin": "admin123"}

@user_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username in USERS and USERS[username] == password:
            session["user"] = username
            flash("Login successful!", "success")
            return redirect(url_for("dashboard_bp.dashboard"))
        else:
            flash("Invalid credentials.", "danger")
    return render_template("login.html")

@user_bp.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged out.", "info")
    return redirect(url_for("user_bp.login"))
