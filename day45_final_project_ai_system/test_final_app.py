"""
Automated test suite for Day 45 Final Project (Nexus AI Command Center).
Run: python day45_final_project_ai_system/test_final_app.py
"""
from app import app


def run_tests():
    c = app.test_client()

    assert c.get("/").status_code == 200
    assert c.get("/api/overview").get_json()["status"] == "online"

    r = c.post("/api/chat", json={"message": "what is machine learning?"})
    assert r.status_code == 200 and r.get_json()["intent"] == "machine_learning"

    r = c.post("/api/predict/house", json={"sqft": 1800, "bedrooms": 3, "bathrooms": 2, "age": 4, "location_score": 8.5})
    assert r.status_code == 200 and r.get_json()["lakhs"] > 50

    r = c.post("/api/predict/student", json={"study_hours": 7, "attendance": 90, "prev_score": 80, "assignments": 9})
    assert r.status_code == 200 and r.get_json()["label"] == "PASS"

    r = c.post("/api/predict/spam", json={"text": "FREE lottery prize winner claim urgent cash!"})
    assert r.status_code == 200 and r.get_json()["is_spam"] is True

    r = c.post("/api/analyze/sentiment", json={"text": "This app is awesome, fast, and clean!"})
    assert r.status_code == 200 and r.get_json()["label"] == "POSITIVE"

    r = c.post("/api/automation/digest", json={})
    assert r.status_code == 200 and "Digest" in r.get_json()["digest"]

    print("ALL 8 DAY-45 CAPSTONE TESTS PASSED!")


if __name__ == "__main__":
    run_tests()
