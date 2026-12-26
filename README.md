# 45-Day AI & Machine Learning Roadmap — Days 35 to 45 Complete Suite

Welcome! This package contains **complete, tested, runnable implementations** of **Days 35 to 45** from the 45-Day AI & Machine Learning Roadmap, each featuring a modern, attractive interface.

> **Hinglish Quick Start:** Neeche diye gaye command se ek hi click mein koi bhi day ka project chala sakte ho:
> - **Windows:** `run_all.bat` par double-click karo!
> - **Terminal:** `python run_all.py` run karo!

---

## Folder Structure & Tasks Covered

| Day | Topic | Practical Task | Folder | How to Run |
|-----|-------|----------------|--------|------------|
| **35** | Project 5 | Simple AI Chatbot | `day35_simple_ai_chatbot/` | `python day35_simple_ai_chatbot/app.py` (Port 5035) or `cli_chat.py` |
| **36** | Flask Basics | Install Flask & Web Framework | `day36_flask_basics/` | `python day36_flask_basics/app.py` (Port 5036) |
| **37** | ML API | Prediction REST API | `day37_ml_prediction_api/` | `python day37_ml_prediction_api/app.py` (Port 5037) |
| **38** | Frontend | HTML Interface / Create UI | `day38_frontend_html_ui/` | Open `day38_frontend_html_ui/index.html` in any browser |
| **39** | AI Web App | Connect Model with UI | `day39_ai_web_app/` | `python day39_ai_web_app/app.py` (Port 5039) |
| **40** | Deployment | Streamlit Deploy AI App | `day40_streamlit_deployment/` | `streamlit run day40_streamlit_deployment/app.py` (Port 8501) |
| **41** | GitHub | Code Version Control | `day41_github_version_control/` | Open `index.html` or run `python setup_git.py` |
| **42** | Portfolio | AI Project Portfolio | `day42_ai_project_portfolio/` | Open `day42_ai_project_portfolio/index.html` in any browser |
| **43** | AI Automation | Automation Bot | `day43_ai_automation_bot/` | `python day43_ai_automation_bot/app.py` (Port 5043) or `automation_bot.py` |
| **44** | AI Product | Package AI App | `day44_ai_product_package/` | `python day44_ai_product_package/run_product.py` |
| **45** | Final Project | Complete AI System | `day45_final_project_ai_system/` | `python day45_final_project_ai_system/app.py` (Port 5045) |

---

## Requirements

Most packages are standard and already installed in Python 3.10–3.13 environments. If running on a fresh machine:

```bash
pip install -r requirements.txt
```

Notice: **Zero paid API keys required!** All ML models, NLP classifiers, chatbot engines, and automation tools run 100% locally and offline using scikit-learn, Flask, Streamlit, NumPy, Pandas, and Joblib.

---

## Quick Run (Master Interactive Launcher)

```bash
python run_all.py
```

Or open the standalone visual portal `index.html` directly in your browser to browse all 11 projects and launch commands.

---

## Automated Tests

Each server/package task includes automated verification:
- `python day37_ml_prediction_api/test_api.py`
- `python day44_ai_product_package/tests/test_package.py`
- `python day45_final_project_ai_system/test_final_app.py`

---

## Deployment Ready
- **Streamlit Cloud:** `day40_streamlit_deployment/` includes `requirements.txt` and `.streamlit/config.toml`.
- **Docker / Render / Railway:** `day44_ai_product_package/` and `day45_final_project_ai_system/` include `Dockerfile` and `Procfile`.
- **GitHub Actions CI:** `day41_github_version_control/.github/workflows/ci.yml`.
