"""Unit tests for Day 44 packaged AI product."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ai_suite import AISuiteProduct


def test_all():
    p = AISuiteProduct()
    assert p.health()["status"] == "ok"
    assert p.analyze_sentiment("great awesome clean app")["label"] == "POSITIVE"
    assert p.analyze_sentiment("bad broken slow error")["label"] == "NEGATIVE"
    assert p.check_spam("free winner lottery cash urgent")["is_spam"] is True
    assert p.check_spam("meeting tomorrow at noon")["is_spam"] is False
    assert p.estimate_house_lakhs(1600, 3)["estimated_lakhs"] > 80
    print("ALL DAY-44 PACKAGE UNIT TESTS PASSED!")


if __name__ == "__main__":
    test_all()
