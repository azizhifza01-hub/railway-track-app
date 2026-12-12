from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from db import get_sql_connection

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_sql_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM Admins WHERE username = ? AND password = ?",
            (username, password)
        )
        admin = cursor.fetchone()
        conn.close()

        if admin:
            session["admin"] = username
            flash("Admin login successful!", "success")
            return redirect(url_for("tracks.home"))
        else:
            flash("Invalid username or password!", "danger")

    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.pop("admin", None)
    flash("Logged out successfully.", "info")
    return redirect(url_for("tracks.home"))