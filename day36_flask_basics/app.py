"""
Day 36 - Flask Basics (Python Web Framework)
Demonstrates: Installation check, routes, dynamic URLs, Jinja2 templates,
POST form handling, JSON API endpoints, and error handling.
Run: python day36_flask_basics/app.py
URL: http://127.0.0.1:5036
"""
import datetime
import platform
import flask
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# In-memory guestbook notes to demonstrate POST + state
notes = [
    {"author": "System", "message": "Flask is installed and serving requests cleanly!", "time": "Boot"}
]


@app.route("/")
def home():
    info = {
        "flask_version": flask.__version__,
        "python_version": platform.python_version(),
        "os": f"{platform.system()} {platform.release()}",
        "server_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    return render_template("index.html", info=info, notes=notes)


@app.route("/about")
def about():
    concepts = [
        {"title": "Routing (@app.route)", "desc": "Maps URL paths like /about or /hello/<name> to Python view functions."},
        {"title": "Jinja2 Templates", "desc": "Dynamically injects Python variables, loops, and conditions into HTML."},
        {"title": "HTTP Methods (GET/POST)", "desc": "Handles reading pages (GET) and submitting forms or JSON payloads (POST)."},
        {"title": "JSON Responses (jsonify)", "desc": "Returns structured JSON data ideal for APIs and frontend JavaScript."},
        {"title": "Static Assets", "desc": "Serves CSS, JS, and images cleanly via url_for('static', filename=...)."},
        {"title": "Error Handlers", "desc": "Graceful custom 404/500 responses instead of raw tracebacks."},
    ]
    return render_template("about.html", concepts=concepts)


@app.route("/hello/<name>")
def greet_user(name):
    return jsonify({
        "route": f"/hello/{name}",
        "greeting": f"Welcome to Flask, {name}!",
        "tip": "This demonstrates dynamic URL parameters in Flask.",
        "timestamp": datetime.datetime.now().isoformat(),
    })


@app.route("/api/info")
def api_info():
    return jsonify({
        "status": "running",
        "day": 36,
        "topic": "Flask Basics",
        "flask_version": flask.__version__,
        "python_version": platform.python_version(),
        "routes": ["/", "/about", "/hello/<name>", "/api/info", "/api/notes", "/api/echo"],
    })


@app.route("/api/notes", methods=["GET", "POST"])
def manage_notes():
    if request.method == "POST":
        data = request.get_json(silent=True) or request.form
        author = str(data.get("author", "Student")).strip() or "Student"
        message = str(data.get("message", "")).strip()
        if not message:
            return jsonify({"error": "Message cannot be empty"}), 400
        entry = {
            "author": author[:40],
            "message": message[:240],
            "time": datetime.datetime.now().strftime("%I:%M %p"),
        }
        notes.insert(0, entry)
        return jsonify({"saved": True, "entry": entry, "total": len(notes)}), 201
    return jsonify({"notes": notes, "total": len(notes)})


@app.route("/api/echo", methods=["POST"])
def echo():
    payload = request.get_json(silent=True) or {}
    return jsonify({"received": payload, "method": request.method, "keys": list(payload.keys())})


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Route not found", "status": 404, "try": "/api/info"}), 404


if __name__ == "__main__":
    print(f"Flask {flask.__version__} ready! Open http://127.0.0.1:5036")
    app.run(host="127.0.0.1", port=5036, debug=False)
