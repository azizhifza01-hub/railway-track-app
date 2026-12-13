from flask import Flask, render_template, session, request, redirect, url_for, flash
from datetime import datetime
from db import get_sql_connection
from routes.auth import auth_bp
from routes.tracks import tracks_bp

app = Flask(__name__)
app.secret_key = "@railway777"

app.register_blueprint(auth_bp)
app.register_blueprint(tracks_bp)

@app.before_request
def check_admin_access():
    protected_endpoints = ["tracks.add_track", "tracks.update_status"]
    if request.endpoint in protected_endpoints and "admin" not in session:
        flash("Please login as Admin first!", "danger")
        return redirect(url_for("auth.login"))

@app.context_processor
def inject_global_data():
    conn = get_sql_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Tracks")
    total_tracks = cursor.fetchone()[0]
    conn.close()
    return {
        "total_tracks": total_tracks,
        "current_year": datetime.now().year
    }

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

if __name__ == "_main_":
    app.run(debug=True)
