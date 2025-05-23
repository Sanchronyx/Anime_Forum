from flask import Blueprint, request, render_template, redirect, flash, session
from models import db, User
from flask_login import login_user, logout_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):  # use model's check_password
            login_user(user)  # <-- this is key
            flash("Login successful!")
            return redirect("/")
        else:
            flash("Invalid username or password.")
            return redirect("/login")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    logout_user()
    flash("You’ve been logged out.")
    return redirect("/login")

