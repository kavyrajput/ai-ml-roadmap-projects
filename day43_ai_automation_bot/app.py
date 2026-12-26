"""
Day 43 - AI Automation Bot Web Dashboard
Run: python day43_ai_automation_bot/app.py
URL: http://127.0.0.1:5043
"""
from flask import Flask, jsonify, render_template, request
import automation_bot as bot

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/run/csv", methods=["POST"])
def run_csv():
    return jsonify(bot.analyze_csv())


@app.route("/api/run/text", methods=["POST"])
def run_text():
    data = request.get_json(silent=True) or {}
    raw = str(data.get("text", "")).strip()
    if raw:
        lines = raw.splitlines()
    else:
        lines = (bot.SAMPLE_DIR / "feedback_messages.txt").read_text(encoding="utf-8").splitlines()
    return jsonify(bot.batch_scan_texts(lines))


@app.route("/api/run/files", methods=["POST"])
def run_files():
    return jsonify(bot.classify_files_preview())


@app.route("/api/run/digest", methods=["POST"])
def run_digest():
    return jsonify({"digest": bot.generate_executive_digest()})


if __name__ == "__main__":
    print("Day 43 AI Automation Bot running at http://127.0.0.1:5043")
    app.run(host="127.0.0.1", port=5043, debug=False)
