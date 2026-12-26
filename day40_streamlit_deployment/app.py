"""
Day 40 - Streamlit AI App (Deployment Ready)
Multi-page interactive AI Suite ready for Streamlit Community Cloud.
Run: streamlit run day40_streamlit_deployment/app.py
"""
import json
import sys
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "day35_simple_ai_chatbot"))
sys.path.insert(0, str(ROOT.parent / "day37_ml_prediction_api"))

st.set_page_config(
    page_title="Day 40 — AI Deployment Suite",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
  .hero-box {
    background: linear-gradient(135deg, rgba(99,102,241,0.22), rgba(6,182,212,0.18));
    border: 1px solid rgba(99,102,241,0.35);
    border-radius: 16px;
    padding: 22px 26px;
    margin-bottom: 20px;
  }
  .hero-box h1 { margin: 0 0 6px 0; font-size: 2rem; }
  .hero-box p { margin: 0; opacity: 0.85; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_assets():
    models_dir = ROOT.parent / "day37_ml_prediction_api" / "models"
    try:
        if not (models_dir / "house_price_model.joblib").exists():
            raise FileNotFoundError("Models missing")
        house = joblib.load(models_dir / "house_price_model.joblib")
        student = joblib.load(models_dir / "student_result_model.joblib")
        spam = joblib.load(models_dir / "spam_detector_model.joblib")
        metrics = json.loads((models_dir / "metrics.json").read_text(encoding="utf-8"))
        return house, student, spam, metrics
    except Exception:
        # Handle Python / scikit-learn version mismatch gracefully (e.g. Streamlit Cloud)
        try:
            from train_model import train_and_save_all
            train_and_save_all()
            house = joblib.load(models_dir / "house_price_model.joblib")
            student = joblib.load(models_dir / "student_result_model.joblib")
            spam = joblib.load(models_dir / "spam_detector_model.joblib")
            metrics = json.loads((models_dir / "metrics.json").read_text(encoding="utf-8"))
            return house, student, spam, metrics
        except Exception:
            # In-memory fallback for read-only cloud containers
            from sklearn.ensemble import RandomForestRegressor
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.linear_model import LogisticRegression
            from sklearn.metrics import accuracy_score, r2_score
            from sklearn.model_selection import train_test_split
            from sklearn.naive_bayes import MultinomialNB
            from sklearn.pipeline import Pipeline

            rng = np.random.default_rng(42)
            n = 600
            sqft = rng.uniform(450, 3800, n)
            bedrooms = rng.integers(1, 6, n)
            bathrooms = np.clip(bedrooms - rng.integers(0, 2, n), 1, 5)
            age = rng.integers(0, 35, n)
            loc = rng.uniform(2, 10, n)
            price = np.clip(0.042 * sqft + 7.5 * bedrooms + 4.2 * bathrooms - 0.75 * age + 6.8 * loc + rng.normal(0, 6.0, n), 12.0, None)
            Xh = np.column_stack([sqft, bedrooms, bathrooms, age, loc])
            Xh_tr, Xh_te, yh_tr, yh_te = train_test_split(Xh, price, test_size=0.2, random_state=42)
            house = RandomForestRegressor(n_estimators=80, random_state=42).fit(Xh_tr, yh_tr)

            m = 500
            sh = rng.uniform(0.5, 12, m)
            att = rng.uniform(35, 100, m)
            ps = rng.uniform(25, 98, m)
            asg = rng.integers(0, 11, m)
            passed = (0.75 * sh + 0.08 * att + 0.06 * ps + 0.45 * asg - 12.8 + rng.normal(0, 0.9, m) > 0).astype(int)
            Xs = np.column_stack([sh, att, ps, asg])
            Xs_tr, Xs_te, ys_tr, ys_te = train_test_split(Xs, passed, test_size=0.2, random_state=42)
            student = LogisticRegression(random_state=42).fit(Xs_tr, ys_tr)

            spam_samples = [
                "Congratulations you won a free lottery prize claim now",
                "Win cash reward instantly click this urgent link",
                "FREE gift card worth 500 dollars act now limited offer",
                "Claim your bonus prize money verify bank account today",
                "Urgent your account is suspended click here immediately",
                "Earn 5000 per day working from home guaranteed income",
                "Limited time offer free iPhone winner click link",
                "Double your bitcoin investment in 24 hours guaranteed profit",
            ] * 5
            ham_samples = [
                "Hey are we still meeting for lunch at 1 pm tomorrow",
                "Please review the attached project report before Friday",
                "Reminder our team standup call starts in 15 minutes",
                "Can you send me the Python notebook from yesterday lecture",
                "Here are the meeting notes and action items from today",
                "Thanks for helping debug the Flask API endpoint earlier",
                "I pushed the updated model code to the main GitHub branch",
                "The dataset cleaning script finished without any errors",
            ] * 5
            texts = spam_samples + ham_samples
            labels = [1] * len(spam_samples) + [0] * len(ham_samples)
            Xt_tr, Xt_te, yt_tr, yt_te = train_test_split(texts, labels, test_size=0.25, random_state=42, stratify=labels)
            spam = Pipeline([("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")), ("nb", MultinomialNB())]).fit(Xt_tr, yt_tr)

            metrics = {
                "house_price_r2": round(float(r2_score(yh_te, house.predict(Xh_te))), 4),
                "student_result_accuracy": round(float(accuracy_score(ys_te, student.predict(Xs_te))), 4),
                "spam_detector_accuracy": round(float(accuracy_score(yt_te, spam.predict(Xt_te))), 4),
            }
            return house, student, spam, metrics


house_model, student_model, spam_model, metrics = load_assets()

st.sidebar.title("🚀 AI Cloud Suite")
st.sidebar.caption("Day 40 • Streamlit Deployment")
page = st.sidebar.radio(
    "Navigate",
    ["🏠 Overview", "🏡 House Price ML", "🎓 Student Predictor", "🛡️ Spam Detector", "🤖 AI Chatbot", "📊 Analytics"],
)
st.sidebar.divider()
st.sidebar.success("Status: Ready to Deploy")
st.sidebar.caption("Push folder to GitHub → deploy on share.streamlit.io")

if page == "🏠 Overview":
    st.markdown(
        '<div class="hero-box"><h1>AI & ML Deployment Hub</h1>'
        '<p>Cloud-ready Streamlit multi-page application integrating real trained ML models, NLP, chatbot, and interactive charts.</p></div>',
        unsafe_allow_html=True,
    )
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("House Model R²", f"{metrics['house_price_r2']*100:.1f}%")
    c2.metric("Student Accuracy", f"{metrics['student_result_accuracy']*100:.1f}%")
    c3.metric("Spam Accuracy", f"{metrics['spam_detector_accuracy']*100:.1f}%")
    c4.metric("Deployment", "Streamlit Cloud")
    st.info("Use the sidebar to switch between live AI prediction tools, Nova Chatbot, and Dataset Analytics.")

elif page == "🏡 House Price ML":
    st.header("🏡 House Price Estimator")
    col1, col2 = st.columns(2)
    with col1:
        sqft = st.slider("Area (sq.ft)", 450, 3800, 1650, 50)
        bedrooms = st.selectbox("Bedrooms", [1, 2, 3, 4, 5], index=2)
        bathrooms = st.selectbox("Bathrooms", [1, 2, 3, 4], index=1)
        age = st.slider("Property Age (years)", 0, 35, 5)
        loc = st.slider("Location Score (1–10)", 1.0, 10.0, 8.0, 0.5)
    with col2:
        pred = float(house_model.predict(np.array([[sqft, bedrooms, bathrooms, age, loc]]))[0])
        pred = max(12.0, round(pred, 2))
        st.metric("Predicted Property Price", f"₹ {pred:,.2f} Lakhs")
        st.metric("Approx. Rate / sq.ft", f"₹ {(pred * 100000) / sqft:,.0f}")
        st.progress(min(100, int((pred / 280) * 100)))

elif page == "🎓 Student Predictor":
    st.header("🎓 Student Pass / Fail Predictor")
    c1, c2 = st.columns(2)
    with c1:
        hours = st.slider("Study Hours / Day", 0.5, 12.0, 6.0, 0.5)
        attendance = st.slider("Attendance (%)", 35, 100, 85)
        prev = st.slider("Previous Score (%)", 25, 98, 74)
        asg = st.slider("Assignments Completed (0–10)", 0, 10, 8)
    with c2:
        probs = student_model.predict_proba(np.array([[hours, attendance, prev, asg]]))[0]
        pass_p = float(probs[1])
        if pass_p >= 0.5:
            st.success(f"### Prediction: PASS ({pass_p*100:.1f}%)")
        else:
            st.error(f"### Prediction: FAIL ({(1-pass_p)*100:.1f}% risk)")
        st.bar_chart(pd.DataFrame({"Probability": [probs[0], probs[1]]}, index=["FAIL", "PASS"]))

elif page == "🛡️ Spam Detector":
    st.header("🛡️ NLP Spam Email / SMS Detector")
    msg = st.text_area("Enter message text", "Congratulations! You won a free gift card claim now urgent link!")
    if st.button("Classify Message", type="primary"):
        probs = spam_model.predict_proba([msg])[0]
        if probs[1] >= 0.5:
            st.error(f"🚨 **SPAM DETECTED** (Confidence: {probs[1]*100:.1f}%)")
        else:
            st.success(f"✅ **SAFE (HAM)** (Confidence: {probs[0]*100:.1f}%)")
        st.bar_chart(pd.DataFrame({"Probability": [probs[0], probs[1]]}, index=["Safe", "Spam"]))

elif page == "🤖 AI Chatbot":
    st.header("🤖 Nova AI Chatbot")
    try:
        from chatbot_engine import SimpleAIChatbot
        if "st_bot" not in st.session_state:
            st.session_state.st_bot = SimpleAIChatbot()
        if "st_chat" not in st.session_state:
            st.session_state.st_chat = [("assistant", "Hello! Ask me about AI, ML, Flask, GitHub, or quick math!")]
        for role, text in st.session_state.st_chat:
            with st.chat_message(role):
                st.markdown(text)
        prompt = st.chat_input("Type your message...")
        if prompt:
            st.session_state.st_chat.append(("user", prompt))
            reply, intent, conf = st.session_state.st_bot.reply(prompt)
            st.session_state.st_chat.append(("assistant", f"{reply}\n\n*Intent: `{intent}` ({conf:.0%})*"))
            st.rerun()
    except Exception as exc:
        st.warning(f"Chatbot module unavailable: {exc}")

elif page == "📊 Analytics":
    st.header("📊 Simulated Property Market Analytics")
    rng = np.random.default_rng(7)
    df = pd.DataFrame({
        "SqFt": rng.integers(600, 3200, 60),
        "Bedrooms": rng.integers(1, 5, 60),
        "LocationScore": np.round(rng.uniform(3, 10, 60), 1),
    })
    df["PredictedLakhs"] = np.round(
        house_model.predict(np.column_stack([df["SqFt"], df["Bedrooms"], np.maximum(1, df["Bedrooms"] - 1), np.full(60, 5), df["LocationScore"]])),
        1,
    )
    st.scatter_chart(df, x="SqFt", y="PredictedLakhs", color="Bedrooms")
    st.dataframe(df.head(12), use_container_width=True)
