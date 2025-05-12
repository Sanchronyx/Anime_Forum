from flask import Blueprint, request, redirect, render_template, flash, url_for
from supabase import create_client
import config

auth_bp = Blueprint("auth", __name__)
supabase = create_client(config.SUPABASE_URL, config.SUPABASE_KEY)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        # Register user with Supabase Auth
        result = supabase.auth.sign_up({"username" : email, "email": email, "password": password})

        if result.get("error"):
            flash("Registration failed: " + result["error"]["message"])
            return redirect("/register")

        user = result.get("user")
        if user:
            # Optionally insert username into a profile table
            supabase.table("user_profiles").insert({
                "id": user["id"],
                "username": username
            }).execute()

        return redirect("/login")
    return render_template("register.html")
