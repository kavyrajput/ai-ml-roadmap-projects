"""CLI entrypoint for ai_suite product package."""
import json
from .core import AISuiteProduct


def main():
    product = AISuiteProduct()
    print("=" * 58)
    print(f"  {product.meta.name} v{product.meta.version} — Packaged Demo")
    print("=" * 58)
    print("\n[1] Health Check:")
    print(json.dumps(product.health(), indent=2))
    print("\n[2] Sentiment Analysis:")
    print(json.dumps(product.analyze_sentiment("This packaged AI app is awesome, fast, and clean!"), indent=2))
    print("\n[3] Spam Risk Check:")
    print(json.dumps(product.check_spam("URGENT! Winner claim your FREE cash prize click now!"), indent=2))
    print("\n[4] House Valuation Estimate:")
    print(json.dumps(product.estimate_house_lakhs(sqft=1750, bedrooms=3, age=4, location_score=8.5), indent=2))


if __name__ == "__main__":
    main()
