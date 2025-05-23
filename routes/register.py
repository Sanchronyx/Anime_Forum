from flask import Blueprint, request, redirect, render_template, flash, url_for
from flask_login import login_user
from werkzeug.security import generate_password_hash
from models import db, User

register_bp = Blueprint("register", __name__)

@register_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        if User.query.filter_by(username=username).first():
            flash("Username already taken.", "warning")
            return redirect(url_for("register.register"))
        if User.query.filter_by(email=email).first():
            flash("Email already registered.", "warning")
            return redirect(url_for("register.register"))

        hashed_pw = generate_password_hash(password)
        user = User(username=username, email=email, password_hash=hashed_pw)
        db.session.add(user)
        db.session.commit()
        login_user(user)
        flash("Registration successful! You’re now logged in.", "success")
        return redirect(url_for("home"))

    return render_template("register.html")
