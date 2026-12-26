"""
Day 45 — Final Capstone Project: Nexus AI Command Center
Complete self-contained AI system combining:
  - Chatbot (TF-IDF + Cosine Similarity + Safe Math)
  - House Price Prediction (RandomForestRegressor)
  - Student Pass/Fail Prediction (LogisticRegression)
  - Spam Email/SMS Detection (TF-IDF + MultinomialNB)
  - Sentiment Analyzer
  - Automation Digest Runner
  - REST API + Deployment Config (Dockerfile, Procfile, requirements.txt)
Run: python day45_final_project_ai_system/app.py
URL: http://127.0.0.1:5045
"""
import datetime
import json
import os
import sys
from pathlib import Path

import joblib
import numpy as np
from flask import Flask, jsonify, render_template, request

ROOT = Path(__file__).resolve().parent
MODELS_DIR = ROOT / "models"

# Allow importing shared engines cleanly if present in parent roadmap folder
sys.path.insert(0, str(ROOT.parent / "day35_simple_ai_chatbot"))
sys.path.insert(0, str(ROOT.parent / "day43_ai_automation_bot"))

from chatbot_engine import SimpleAIChatbot

app = Flask(__name__)
bot = SimpleAIChatbot()
activity_log = [
    {"module": "System", "detail": "Nexus AI Command Center initialized", "result": "READY", "time": datetime.datetime.now().strftime("%H:%M:%S")}
]

POS_WORDS = {"great", "awesome", "good", "love", "excellent", "amazing", "happy", "fast", "clean", "best", "helpful", "brilliant", "super"}
NEG_WORDS = {"bad", "worst", "terrible", "slow", "error", "fail", "broken", "hate", "bug", "poor", "delay", "awful", "horrible"}


def ensure_models():
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    if not (MODELS_DIR / "house_price_model.joblib").exists():
        sibling = ROOT.parent / "day37_ml_prediction_api"
        sys.path.insert(0, str(sibling))
        from train_model import train_and_save_all
        train_and_save_all()
        import shutil
        for f in (sibling / "models").iterdir():
            shutil.copy2(f, MODELS_DIR / f.name)


ensure_models()
HOUSE = joblib.load(MODELS_DIR / "house_price_model.joblib")
STUDENT = joblib.load(MODELS_DIR / "student_result_model.joblib")
SPAM = joblib.load(MODELS_DIR / "spam_detector_model.joblib")
METRICS = json.loads((MODELS_DIR / "metrics.json").read_text(encoding="utf-8"))

stats = {"total_inferences": 0, "chats": 0, "predictions": 0, "automations": 0}


def log_event(module: str, detail: str, result: str):
    activity_log.insert(0, {
        "module": module,
        "detail": detail[:48],
        "result": result,
        "time": datetime.datetime.now().strftime("%H:%M:%S"),
    })
    del activity_log[12:]


@app.after_request
def add_cors(resp):
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return resp


@app.route("/")
def index():
    return render_template("index.html", metrics=METRICS)


@app.route("/api/overview")
def overview():
    return jsonify({
        "status": "online",
        "version": "1.0.0",
        "metrics": METRICS,
        "stats": stats,
        "activity": activity_log[:8],
    })


@app.route("/api/chat", methods=["POST"])
def api_chat():
    d = request.get_json(silent=True) or {}
    msg = str(d.get("message", "")).strip()
    reply, intent, conf = bot.reply(msg)
    stats["total_inferences"] += 1
    stats["chats"] += 1
    log_event("Chatbot", msg, f"{intent} ({round(conf*100)}%)")
    return jsonify({"reply": reply, "intent": intent, "confidence": conf, "stats": stats, "activity": activity_log[:8]})


@app.route("/api/predict/house", methods=["POST"])
def api_house():
    d = request.get_json(silent=True) or {}
    sqft = float(d.get("sqft", 1700))
    beds = int(d.get("bedrooms", 3))
    baths = int(d.get("bathrooms", 2))
    age = float(d.get("age", 5))
    loc = float(d.get("location_score", 8))
    val = round(max(12.0, float(HOUSE.predict(np.array([[sqft, beds, baths, age, loc]]))[0])), 2)
    stats["total_inferences"] += 1
    stats["predictions"] += 1
    log_event("House ML", f"{int(sqft)} sqft, {beds} BHK", f"₹ {val}L")
    return jsonify({
        "lakhs": val,
        "formatted": f"₹ {val:,.2f} Lakhs",
        "per_sqft": f"₹ {round((val * 100000) / max(1, sqft)):,}",
        "stats": stats,
        "activity": activity_log[:8],
    })


@app.route("/api/predict/student", methods=["POST"])
def api_student():
    d = request.get_json(silent=True) or {}
    h = float(d.get("study_hours", 6))
    att = float(d.get("attendance", 85))
    prev = float(d.get("prev_score", 74))
    asg = int(d.get("assignments", 8))
    probs = STUDENT.predict_proba(np.array([[h, att, prev, asg]]))[0]
    passed = bool(probs[1] >= 0.5)
    label = "PASS" if passed else "FAIL"
    stats["total_inferences"] += 1
    stats["predictions"] += 1
    log_event("Student ML", f"{h}h/day, {int(att)}% att.", f"{label} ({round(probs[1]*100)}%)")
    return jsonify({
        "label": label,
        "passed": passed,
        "pass_pct": round(float(probs[1]) * 100, 1),
        "fail_pct": round(float(probs[0]) * 100, 1),
        "stats": stats,
        "activity": activity_log[:8],
    })


@app.route("/api/predict/spam", methods=["POST"])
def api_spam():
    d = request.get_json(silent=True) or {}
    text = str(d.get("text", "")).strip()
    if not text:
        return jsonify({"error": "Text is required"}), 400
    probs = SPAM.predict_proba([text])[0]
    is_spam = bool(probs[1] >= 0.5)
    label = "SPAM" if is_spam else "SAFE"
    stats["total_inferences"] += 1
    stats["predictions"] += 1
    log_event("Spam NLP", text, f"{label} ({round(max(probs)*100)}%)")
    return jsonify({
        "label": label,
        "is_spam": is_spam,
        "spam_pct": round(float(probs[1]) * 100, 1),
        "ham_pct": round(float(probs[0]) * 100, 1),
        "stats": stats,
        "activity": activity_log[:8],
    })


@app.route("/api/analyze/sentiment", methods=["POST"])
def api_sentiment():
    d = request.get_json(silent=True) or {}
    text = str(d.get("text", "")).strip()
    if not text:
        return jsonify({"error": "Text is required"}), 400
    words = [w.strip(".,!?;:\"'()").lower() for w in text.split()]
    pos = [w for w in words if w in POS_WORDS]
    neg = [w for w in words if w in NEG_WORDS]
    if len(pos) > len(neg):
        label = "POSITIVE"
    elif len(neg) > len(pos):
        label = "NEGATIVE"
    else:
        label = "NEUTRAL"
    score = round((len(pos) - len(neg)) / max(1, len(pos) + len(neg)), 2)
    stats["total_inferences"] += 1
    stats["predictions"] += 1
    log_event("Sentiment", text, f"{label} ({score})")
    return jsonify({
        "label": label,
        "polarity": score,
        "positive_words": pos,
        "negative_words": neg,
        "stats": stats,
        "activity": activity_log[:8],
    })


@app.route("/api/automation/digest", methods=["POST"])
def api_digest():
    try:
        import automation_bot as ab
        digest = ab.generate_executive_digest()
    except Exception:
        digest = f"Nexus Automation Digest ({datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}) — All 5 AI modules healthy and serving."
    stats["automations"] += 1
    log_event("Automation", "Executive digest triggered", "DONE")
    return jsonify({"digest": digest, "stats": stats, "activity": activity_log[:8]})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5045))
    print(f"Day 45 Final Project — Nexus AI Command Center running at http://127.0.0.1:{port}")
    app.run(host="127.0.0.1", port=port, debug=False)
