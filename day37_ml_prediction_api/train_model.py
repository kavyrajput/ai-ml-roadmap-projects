"""
Day 37 - ML Model Trainer
Trains 3 real scikit-learn models (House Price Regressor, Student Result Classifier,
Spam Email NLP Classifier) and saves them cleanly with joblib.
"""
import json
from pathlib import Path
import joblib
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, r2_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

MODELS_DIR = Path(__file__).resolve().parent / "models"


def train_and_save_all() -> dict:
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)

    # 1. House Price Prediction (INR Lakhs)
    n = 600
    sqft = rng.uniform(450, 3800, n)
    bedrooms = rng.integers(1, 6, n)
    bathrooms = np.clip(bedrooms - rng.integers(0, 2, n), 1, 5)
    age = rng.integers(0, 35, n)
    location_score = rng.uniform(2, 10, n)  # 10 = prime area
    noise = rng.normal(0, 6.0, n)
    price_lakhs = (
        0.042 * sqft
        + 7.5 * bedrooms
        + 4.2 * bathrooms
        - 0.75 * age
        + 6.8 * location_score
        + noise
    )
    price_lakhs = np.clip(price_lakhs, 12.0, None)
    X_house = np.column_stack([sqft, bedrooms, bathrooms, age, location_score])
    Xh_tr, Xh_te, yh_tr, yh_te = train_test_split(X_house, price_lakhs, test_size=0.2, random_state=42)
    house_model = RandomForestRegressor(n_estimators=80, random_state=42)
    house_model.fit(Xh_tr, yh_tr)
    house_r2 = round(float(r2_score(yh_te, house_model.predict(Xh_te))), 4)
    joblib.dump(house_model, MODELS_DIR / "house_price_model.joblib")

    # 2. Student Pass/Fail Prediction
    m = 500
    study_hours = rng.uniform(0.5, 12, m)
    attendance = rng.uniform(35, 100, m)
    prev_score = rng.uniform(25, 98, m)
    assignments = rng.integers(0, 11, m)
    latent = 0.75 * study_hours + 0.08 * attendance + 0.06 * prev_score + 0.45 * assignments - 12.8
    passed = (latent + rng.normal(0, 0.9, m) > 0).astype(int)
    X_stu = np.column_stack([study_hours, attendance, prev_score, assignments])
    Xs_tr, Xs_te, ys_tr, ys_te = train_test_split(X_stu, passed, test_size=0.2, random_state=42)
    student_model = LogisticRegression(random_state=42)
    student_model.fit(Xs_tr, ys_tr)
    student_acc = round(float(accuracy_score(ys_te, student_model.predict(Xs_te))), 4)
    joblib.dump(student_model, MODELS_DIR / "student_result_model.joblib")

    # 3. Spam Email / SMS NLP Classifier
    spam_samples = [
        "Congratulations you won a free lottery prize claim now",
        "Win cash reward instantly click this urgent link",
        "FREE gift card worth 500 dollars act now limited offer",
        "Claim your bonus prize money verify bank account today",
        "Urgent your account is suspended click here immediately",
        "Get cheap meds online no prescription discount 90 percent",
        "Earn 5000 per day working from home guaranteed income",
        "Exclusive deal buy now save huge cash free shipping",
        "You have been selected for an exclusive credit card offer",
        "Hot singles waiting for you reply now free membership",
        "Double your bitcoin investment in 24 hours guaranteed profit",
        "Final notice pay fee immediately to claim inheritance",
        "Limited time offer free iPhone winner click link",
        "Call now for free vacation cruise package zero cost",
        "Unlock secret casino bonus free spins deposit now",
    ]
    ham_samples = [
        "Hey are we still meeting for lunch at 1 pm tomorrow",
        "Please review the attached project report before Friday",
        "Reminder our team standup call starts in 15 minutes",
        "Can you send me the Python notebook from yesterday's lecture",
        "Happy birthday wishing you a wonderful year ahead",
        "The invoice for your software subscription has been processed",
        "Let's catch up over coffee after the college seminar",
        "Here are the meeting notes and action items from today",
        "Your package has been shipped and arrives this Tuesday",
        "Thanks for helping debug the Flask API endpoint earlier",
        "I pushed the updated model code to the main GitHub branch",
        "Please confirm your attendance for Monday's workshop",
        "Mom asked if you are coming home for dinner tonight",
        "Great presentation on machine learning metrics today",
        "The dataset cleaning script finished without any errors",
    ]
    texts = spam_samples * 4 + ham_samples * 4
    labels = [1] * (len(spam_samples) * 4) + [0] * (len(ham_samples) * 4)
    Xt_tr, Xt_te, yt_tr, yt_te = train_test_split(texts, labels, test_size=0.25, random_state=42, stratify=labels)
    spam_model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")),
        ("nb", MultinomialNB()),
    ])
    spam_model.fit(Xt_tr, yt_tr)
    spam_acc = round(float(accuracy_score(yt_te, spam_model.predict(Xt_te))), 4)
    joblib.dump(spam_model, MODELS_DIR / "spam_detector_model.joblib")

    metrics = {
        "house_price_r2": house_r2,
        "student_result_accuracy": student_acc,
        "spam_detector_accuracy": spam_acc,
    }
    (MODELS_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    return metrics


if __name__ == "__main__":
    m = train_and_save_all()
    print("Trained & saved models successfully:", json.dumps(m, indent=2))
