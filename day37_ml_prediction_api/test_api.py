"""
Automated test script for Day 37 ML Prediction API.
Uses Flask's built-in test client so it runs instantly without spawning a separate server.
Run: python day37_ml_prediction_api/test_api.py
"""
from app import app


def run_tests():
    client = app.test_client()

    r = client.get("/api/health")
    assert r.status_code == 200 and r.get_json()["models_loaded"] == 3, r.data

    r = client.get("/api/models")
    assert r.status_code == 200 and len(r.get_json()["models"]) == 3, r.data

    r = client.post("/api/predict/house", json={"sqft": 1800, "bedrooms": 3, "bathrooms": 2, "age": 4, "location_score": 8.5})
    assert r.status_code == 200 and r.get_json()["prediction_lakhs"] > 50, r.data

    r = client.post("/api/predict/student", json={"study_hours": 7, "attendance": 92, "prev_score": 82, "assignments": 9})
    assert r.status_code == 200 and r.get_json()["result"] == "PASS", r.data

    r = client.post("/api/predict/spam", json={"text": "Congratulations you won a free cash lottery prize click now!"})
    assert r.status_code == 200 and r.get_json()["is_spam"] is True, r.data

    r = client.post("/api/predict/spam", json={"text": "Let's meet tomorrow for our project team standup call."})
    assert r.status_code == 200 and r.get_json()["is_spam"] is False, r.data

    print("ALL 6 DAY-37 ML API TESTS PASSED!")


if __name__ == "__main__":
    run_tests()
