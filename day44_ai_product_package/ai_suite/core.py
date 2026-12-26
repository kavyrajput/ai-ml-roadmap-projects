"""Core reusable AI product service."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

POS = {"great", "good", "love", "awesome", "excellent", "fast", "clean", "happy", "best", "amazing"}
NEG = {"bad", "slow", "worst", "hate", "bug", "error", "broken", "fail", "poor", "terrible"}
SPAM = {"free", "prize", "lottery", "winner", "urgent", "cash", "bonus", "claim", "click"}


@dataclass
class ProductMeta:
    name: str = "AI Suite Product"
    version: str = "1.0.0"
    author: str = "AI/ML Roadmap Builder"


class AISuiteProduct:
    """Unified packaged AI helper with zero external API keys."""

    def __init__(self):
        self.meta = ProductMeta()

    def analyze_sentiment(self, text: str) -> Dict:
        tokens = {t.strip(".,!?;:\"'()").lower() for t in (text or "").split()}
        p = len(tokens & POS)
        n = len(tokens & NEG)
        if p > n:
            label = "POSITIVE"
        elif n > p:
            label = "NEGATIVE"
        else:
            label = "NEUTRAL"
        score = round((p - n) / max(1, p + n), 2)
        return {"label": label, "polarity": score, "positive_hits": p, "negative_hits": n}

    def check_spam(self, text: str) -> Dict:
        tokens = {t.strip(".,!?;:\"'()").lower() for t in (text or "").split()}
        hits = sorted(tokens & SPAM)
        risk = min(100, len(hits) * 28)
        return {"is_spam": risk >= 50, "risk_percent": risk, "matched_keywords": hits}

    def estimate_house_lakhs(self, sqft: float, bedrooms: int, age: float = 5, location_score: float = 7.5) -> Dict:
        price = 0.042 * sqft + 7.5 * bedrooms + 6.8 * location_score - 0.72 * age + 10
        price = round(max(12.0, price), 2)
        return {"estimated_lakhs": price, "formatted": f"₹ {price:,.2f} Lakhs"}

    def health(self) -> Dict:
        return {"status": "ok", "product": self.meta.name, "version": self.meta.version}
