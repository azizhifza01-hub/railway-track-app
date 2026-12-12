from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from datetime import datetime
from db import get_sql_connection, complaints_collection

tracks_bp = Blueprint("tracks", __name__)

@tracks_bp.route("/")
def home():
    conn = get_sql_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT track_id, track_name, city, status FROM Tracks")
    tracks = cursor.fetchall()
    conn.close()
    return render_template("index.html", tracks=tracks)

@tracks_bp.route("/track/<int:track_id>", methods=["GET", "POST"])
def track_detail(track_id):
    conn = get_sql_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT track_id, track_name, city, status FROM Tracks WHERE track_id = ?", (track_id,))
    track = cursor.fetchone()
    conn.close()

    if not track:
        abort(404)

    if request.method == "POST":
        user_name = request.form["user_name"]
        message = request.form["message"]
        complaints_collection.insert_one({
            "track_id": track_id,
            "user_name": user_name,
            "message": message,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        flash("Your report has been submitted!", "success")
        return redirect(url_for("tracks.track_detail", track_id=track_id))

    complaints = list(complaints_collection.find({"track_id": track_id}))
    return render_template("track_detail.html", track=track, complaints=complaints)

@tracks_bp.route("/add-track", methods=["POST"])
def add_track():
    track_name = request.form["track_name"]
    city = request.form["city"]
    status = request.form["status"]

    conn = get_sql_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Tracks (track_name, city, status) VALUES (?, ?, ?)",
        (track_name, city, status)
    )
    conn.commit()
    conn.close()

    flash("New track added!", "success")
    return redirect(url_for("tracks.home"))

@tracks_bp.route("/update-status/<int:track_id>", methods=["POST"])
def update_status(track_id):
    new_status = request.form["status"]

    conn = get_sql_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Tracks SET status = ? WHERE track_id = ?", (new_status, track_id))
    conn.commit()
    conn.close()

    flash("Track status updated!", "info")
    return redirect(url_for("tracks.home"))
