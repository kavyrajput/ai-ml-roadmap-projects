"""
Day 39 - Full-Stack AI Web App (Model + Attractive Web UI)
Connects 3 real scikit-learn models directly to an interactive multi-tab web interface
with confidence gauges, probability bars, and live prediction history.
Run: python day39_ai_web_app/app.py
URL: http://127.0.0.1:5039
"""
import datetime
import json
import sys
from pathlib import Path
import joblib
import numpy as np
from flask import Flask, jsonify, render_template, request

ROOT_DIR = Path(__file__).resolve().parent
MODELS_DIR = ROOT_DIR / "models"

app = Flask(__name__)
history = []


def ensure_models():
    if not (MODELS_DIR / "house_price_model.joblib").exists():
        # Reuse trainer logic cleanly from Day 37 without hard coupling if copied standalone
        sibling = ROOT_DIR.parent / "day37_ml_prediction_api"
        if (sibling / "models" / "house_price_model.joblib").exists():
            import shutil
            MODELS_DIR.mkdir(parents=True, exist_ok=True)
            for f in (sibling / "models").iterdir():
                shutil.copy2(f, MODELS_DIR / f.name)
        else:
            sys.path.insert(0, str(sibling))
            from train_model import train_and_save_all
            train_and_save_all()
            import shutil
            MODELS_DIR.mkdir(parents=True, exist_ok=True)
            for f in (sibling / "models").iterdir():
                shutil.copy2(f, MODELS_DIR / f.name)


ensure_models()
HOUSE_MODEL = joblib.load(MODELS_DIR / "house_price_model.joblib")
STUDENT_MODEL = joblib.load(MODELS_DIR / "student_result_model.joblib")
SPAM_MODEL = joblib.load(MODELS_DIR / "spam_detector_model.joblib")
METRICS = json.loads((MODELS_DIR / "metrics.json").read_text(encoding="utf-8"))


@app.route("/")
def index():
    return render_template("index.html", metrics=METRICS)


@app.route("/predict/house", methods=["POST"])
def predict_house():
    d = request.get_json(silent=True) or {}
    X = np.array([[
        float(d.get("sqft", 1500)),
        int(d.get("bedrooms", 3)),
        int(d.get("bathrooms", 2)),
        float(d.get("age", 5)),
        float(d.get("location_score", 7.5)),
    ]])
    val = round(max(12.0, float(HOUSE_MODEL.predict(X)[0])), 2)
    entry = {"type": "House Price", "input": f"{int(X[0,0])} sqft, {int(X[0,1])} BHK", "output": f"₹ {val} Lakhs", "time": datetime.datetime.now().strftime("%H:%M:%S")}
    history.insert(0, entry)
    return jsonify({"lakhs": val, "formatted": f"₹ {val:,.2f} Lakhs", "price_per_sqft": round((val * 100000) / max(1, X[0, 0])), "history": history[:8]})


@app.route("/predict/student", methods=["POST"])
def predict_student():
    d = request.get_json(silent=True) or {}
    X = np.array([[
        float(d.get("study_hours", 5)),
        float(d.get("attendance", 80)),
        float(d.get("prev_score", 70)),
        int(d.get("assignments", 7)),
    ]])
    probs = STUDENT_MODEL.predict_proba(X)[0]
    passed = bool(probs[1] >= 0.5)
    label = "PASS" if passed else "FAIL"
    entry = {"type": "Student Result", "input": f"{X[0,0]}h/day, {int(X[0,1])}% att.", "output": f"{label} ({round(probs[1]*100)}%)", "time": datetime.datetime.now().strftime("%H:%M:%S")}
    history.insert(0, entry)
    return jsonify({
        "label": label, "passed": passed,
        "pass_pct": round(float(probs[1]) * 100, 1),
        "fail_pct": round(float(probs[0]) * 100, 1),
        "history": history[:8],
    })


@app.route("/predict/spam", methods=["POST"])
def predict_spam():
    d = request.get_json(silent=True) or {}
    text = str(d.get("text", "")).strip()
    if not text:
        return jsonify({"error": "Please enter message text"}), 400
    probs = SPAM_MODEL.predict_proba([text])[0]
    is_spam = bool(probs[1] >= 0.5)
    label = "SPAM" if is_spam else "SAFE"
    entry = {"type": "Spam Check", "input": text[:28] + ("..." if len(text) > 28 else ""), "output": f"{label} ({round(max(probs)*100)}%)", "time": datetime.datetime.now().strftime("%H:%M:%S")}
    history.insert(0, entry)
    return jsonify({
        "label": "SPAM DETECTED" if is_spam else "SAFE MESSAGE",
        "is_spam": is_spam,
        "spam_pct": round(float(probs[1]) * 100, 1),
        "ham_pct": round(float(probs[0]) * 100, 1),
        "history": history[:8],
    })


@app.route("/api/history")
def get_history():
    return jsonify({"history": history[:8]})


if __name__ == "__main__":
    print("Day 39 AI Web App running at http://127.0.0.1:5039")
    app.run(host="127.0.0.1", port=5039, debug=False)
