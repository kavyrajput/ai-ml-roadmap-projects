"""
Day 43 - AI Automation Bot Core Engine
Automates 3 practical workflows:
  1. Smart CSV Dataset Report Generator (auto stats, missing values, anomalies)
  2. Batch Text Sentiment & Spam Scanner
  3. Safe Demo Workspace File Classifier / Organizer (preview & apply)
"""
from __future__ import annotations

import datetime
from pathlib import Path
from typing import Dict, List
import pandas as pd

ROOT = Path(__file__).resolve().parent
SAMPLE_DIR = ROOT / "sample_data"

POSITIVE_WORDS = {"great", "awesome", "good", "love", "excellent", "amazing", "happy", "fast", "clean", "best", "helpful", "success"}
NEGATIVE_WORDS = {"bad", "worst", "terrible", "slow", "error", "fail", "broken", "hate", "bug", "poor", "delay", "spam"}
SPAM_WORDS = {"free", "winner", "prize", "lottery", "urgent", "click", "cash", "bonus", "offer", "claim"}

FILE_CATEGORIES = {
    "Documents": {".pdf", ".docx", ".txt", ".md"},
    "Spreadsheets": {".csv", ".xlsx"},
    "Scripts": {".py", ".js", ".html", ".css"},
    "Images": {".png", ".jpg", ".jpeg", ".gif"},
    "Archives": {".zip", ".tar", ".gz"},
}


def analyze_csv(csv_path: Path | None = None) -> Dict:
    target = csv_path or (SAMPLE_DIR / "sales_data.csv")
    df = pd.read_csv(target)
    missing = {k: int(v) for k, v in df.isna().sum().items() if v > 0}
    num_cols = df.select_dtypes(include="number").columns.tolist()
    summary = {}
    for col in num_cols:
        summary[col] = {
            "mean": round(float(df[col].mean()), 2),
            "min": round(float(df[col].min()), 2),
            "max": round(float(df[col].max()), 2),
            "sum": round(float(df[col].sum()), 2),
        }
    return {
        "file": target.name,
        "rows": int(len(df)),
        "columns": list(df.columns),
        "missing_values": missing,
        "numeric_summary": summary,
        "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def batch_scan_texts(lines: List[str]) -> Dict:
    results = []
    counts = {"Positive": 0, "Negative": 0, "Neutral": 0, "SpamFlagged": 0}
    for raw in lines:
        text = raw.strip()
        if not text:
            continue
        words = {w.strip(".,!?;:\"'()").lower() for w in text.split()}
        pos = len(words & POSITIVE_WORDS)
        neg = len(words & NEGATIVE_WORDS)
        spam_hits = len(words & SPAM_WORDS)
        sentiment = "Positive" if pos > neg else ("Negative" if neg > pos else "Neutral")
        is_spam = spam_hits >= 2
        counts[sentiment] += 1
        if is_spam:
            counts["SpamFlagged"] += 1
        results.append({
            "text": text,
            "sentiment": sentiment,
            "spam_risk": "HIGH" if is_spam else "LOW",
            "score": pos - neg,
        })
    return {"total_scanned": len(results), "summary": counts, "items": results}


def classify_files_preview(folder: Path | None = None) -> Dict:
    target = folder or SAMPLE_DIR
    plan = []
    for f in sorted(target.iterdir()):
        if not f.is_file():
            continue
        ext = f.suffix.lower()
        cat = "Others"
        for name, exts in FILE_CATEGORIES.items():
            if ext in exts:
                cat = name
                break
        plan.append({"filename": f.name, "extension": ext or "(none)", "target_folder": cat, "size_bytes": f.stat().st_size})
    return {"folder": str(target.name), "files_found": len(plan), "plan": plan}


def generate_executive_digest() -> str:
    csv_report = analyze_csv()
    sample_texts = (SAMPLE_DIR / "feedback_messages.txt").read_text(encoding="utf-8").splitlines()
    text_report = batch_scan_texts(sample_texts)
    file_plan = classify_files_preview()
    return (
        f"AI Automation Digest ({datetime.datetime.now().strftime('%Y-%m-%d %H:%M')})\n"
        f"- CSV Analyzed: {csv_report['file']} ({csv_report['rows']} rows, {len(csv_report['columns'])} cols)\n"
        f"- Feedback Scanned: {text_report['total_scanned']} msgs | "
        f"+{text_report['summary']['Positive']} Pos / {text_report['summary']['Negative']} Neg / "
        f"{text_report['summary']['SpamFlagged']} Spam flagged\n"
        f"- Files Categorized: {file_plan['files_found']} ready to organize safely"
    )


if __name__ == "__main__":
    print(generate_executive_digest())
