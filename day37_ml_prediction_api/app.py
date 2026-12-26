"""
Day 37 - ML Prediction REST API with Interactive Playground UI
Endpoints:
  GET  /                    -> Interactive API Explorer UI
  GET  /api/health          -> Health check
  GET  /api/models          -> Loaded models & accuracy metrics
  POST /api/predict/house   -> House price prediction (INR Lakhs)
  POST /api/predict/student -> Student Pass/Fail probability
  POST /api/predict/spam    -> Spam vs Ham NLP classifier
Run: python day37_ml_prediction_api/app.py
URL: http://127.0.0.1:5037
"""
import json
from pathlib import Path
import joblib
import numpy as np
from flask import Flask, jsonify, render_template, request
from train_model import MODELS_DIR, train_and_save_all

app = Flask(__name__)


def load_models():
    if not (MODELS_DIR / "house_price_model.joblib").exists():
        train_and_save_all()
    return {
        "house": joblib.load(MODELS_DIR / "house_price_model.joblib"),
        "student": joblib.load(MODELS_DIR / "student_result_model.joblib"),
        "spam": joblib.load(MODELS_DIR / "spam_detector_model.joblib"),
        "metrics": json.loads((MODELS_DIR / "metrics.json").read_text(encoding="utf-8")),
    }


MODELS = load_models()


@app.after_request
def add_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.route("/")
def index():
    return render_template("index.html", metrics=MODELS["metrics"])


@app.route("/api/health")
def health():
    return jsonify({"status": "healthy", "service": "Day 37 ML Prediction API", "models_loaded": 3})


@app.route("/api/models")
def models_info():
    return jsonify({
        "models": [
            {"name": "House Price Regressor", "algorithm": "RandomForestRegressor", "endpoint": "/api/predict/house", "r2_score": MODELS["metrics"]["house_price_r2"]},
            {"name": "Student Result Classifier", "algorithm": "LogisticRegression", "endpoint": "/api/predict/student", "accuracy": MODELS["metrics"]["student_result_accuracy"]},
            {"name": "Spam Email Detector", "algorithm": "TF-IDF + MultinomialNB", "endpoint": "/api/predict/spam", "accuracy": MODELS["metrics"]["spam_detector_accuracy"]},
        ]
    })


@app.route("/api/predict/house", methods=["POST"])
def predict_house():
    data = request.get_json(silent=True) or {}
    try:
        sqft = float(data.get("sqft", 1400))
        bedrooms = int(data.get("bedrooms", 3))
        bathrooms = int(data.get("bathrooms", 2))
        age = float(data.get("age", 5))
        location_score = float(data.get("location_score", 7.5))
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid numeric inputs"}), 400

    features = np.array([[sqft, bedrooms, bathrooms, age, location_score]])
    pred = float(MODELS["house"].predict(features)[0])
    pred_lakhs = round(max(10.0, pred), 2)
    return jsonify({
        "prediction_lakhs": pred_lakhs,
        "formatted_price": f"₹ {pred_lakhs:,.2f} Lakhs",
        "approx_usd": f"$ {round(pred_lakhs * 1200):,}",
        "inputs": {"sqft": sqft, "bedrooms": bedrooms, "bathrooms": bathrooms, "age": age, "location_score": location_score},
    })


@app.route("/api/predict/student", methods=["POST"])
def predict_student():
    data = request.get_json(silent=True) or {}
    try:
        study_hours = float(data.get("study_hours", 5))
        attendance = float(data.get("attendance", 80))
        prev_score = float(data.get("prev_score", 68))
        assignments = int(data.get("assignments", 7))
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid numeric inputs"}), 400

    features = np.array([[study_hours, attendance, prev_score, assignments]])
    probs = MODELS["student"].predict_proba(features)[0]
    label = "PASS" if probs[1] >= 0.5 else "FAIL"
    return jsonify({
        "result": label,
        "pass_probability": round(float(probs[1]), 4),
        "fail_probability": round(float(probs[0]), 4),
        "confidence_percent": round(float(max(probs)) * 100, 1),
    })


@app.route("/api/predict/spam", methods=["POST"])
def predict_spam():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).strip()
    if not text:
        return jsonify({"error": "Field 'text' is required"}), 400
    probs = MODELS["spam"].predict_proba([text])[0]
    is_spam = bool(probs[1] >= 0.5)
    return jsonify({
        "label": "SPAM" if is_spam else "HAM (Safe)",
        "is_spam": is_spam,
        "spam_probability": round(float(probs[1]), 4),
        "ham_probability": round(float(probs[0]), 4),
        "confidence_percent": round(float(max(probs)) * 100, 1),
    })


if __name__ == "__main__":
    print("Day 37 ML Prediction API running at http://127.0.0.1:5037")
    app.run(host="127.0.0.1", port=5037, debug=False)
