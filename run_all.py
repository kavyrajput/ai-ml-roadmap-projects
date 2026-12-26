"""
Master Launcher for 45-Day AI & ML Roadmap (Days 35 - 45)
Run: python run_all.py
"""
import os
import subprocess
import sys
import webbrowser
from pathlib import Path

BASE = Path(__file__).resolve().parent

TASKS = {
    "35": ("Day 35 - Simple AI Chatbot (Flask Web UI)", "script", BASE / "day35_simple_ai_chatbot" / "app.py", "http://127.0.0.1:5035"),
    "35c": ("Day 35 - Simple AI Chatbot (Terminal CLI)", "cli", BASE / "day35_simple_ai_chatbot" / "cli_chat.py", None),
    "36": ("Day 36 - Flask Basics Dashboard", "script", BASE / "day36_flask_basics" / "app.py", "http://127.0.0.1:5036"),
    "37": ("Day 37 - ML Prediction REST API + Explorer", "script", BASE / "day37_ml_prediction_api" / "app.py", "http://127.0.0.1:5037"),
    "38": ("Day 38 - Frontend HTML AI Studio UI", "html", BASE / "day38_frontend_html_ui" / "index.html", None),
    "39": ("Day 39 - AI Web App (Full-Stack ML)", "script", BASE / "day39_ai_web_app" / "app.py", "http://127.0.0.1:5039"),
    "40": ("Day 40 - Streamlit AI Deployment App", "streamlit", BASE / "day40_streamlit_deployment" / "app.py", "http://127.0.0.1:8501"),
    "41": ("Day 41 - GitHub Version Control Studio", "html", BASE / "day41_github_version_control" / "index.html", None),
    "42": ("Day 42 - AI Project Portfolio Website", "html", BASE / "day42_ai_project_portfolio" / "index.html", None),
    "43": ("Day 43 - AI Automation Bot Dashboard", "script", BASE / "day43_ai_automation_bot" / "app.py", "http://127.0.0.1:5043"),
    "44": ("Day 44 - Packaged AI Product CLI Demo", "cli", BASE / "day44_ai_product_package" / "run_product.py", None),
    "45": ("Day 45 - Final Project: Nexus AI Command Center", "script", BASE / "day45_final_project_ai_system" / "app.py", "http://127.0.0.1:5045"),
    "0": ("Open Master Visual Portal (index.html)", "html", BASE / "index.html", None),
}


def print_banner():
    print("\n" + "=" * 66)
    print("   45-Day AI & ML Roadmap — Days 35 to 45 Interactive Launcher")
    print("=" * 66)
    for key in ["0", "35", "35c", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45"]:
        name, _, _, url = TASKS[key]
        extra = f"  [{url}]" if url else ""
        print(f"  [{key:>3}]  {name}{extra}")
    print("  [  q]  Quit")
    print("=" * 66)


def main():
    while True:
        print_banner()
        choice = input("\nSelect task number to launch: ").strip().lower()
        if choice in ("q", "quit", "exit"):
            print("Goodbye! Happy learning.")
            break
        if choice not in TASKS:
            print("Invalid choice. Please enter one of the keys shown above.")
            continue

        name, kind, target, url = TASKS[choice]
        print(f"\n>>> Launching: {name}")
        if kind == "html":
            webbrowser.open(target.as_uri())
            print(f"Opened {target.name} in your default browser.")
        elif kind == "streamlit":
            print("Starting Streamlit server (Press Ctrl+C to stop and return to menu)...")
            try:
                subprocess.run([sys.executable, "-m", "streamlit", "run", str(target)], cwd=str(target.parent))
            except KeyboardInterrupt:
                print("\nReturned to launcher menu.")
        else:
            print("Starting process (Press Ctrl+C to stop and return to menu)...")
            try:
                subprocess.run([sys.executable, str(target)], cwd=str(target.parent))
            except KeyboardInterrupt:
                print("\nReturned to launcher menu.")


if __name__ == "__main__":
    main()
