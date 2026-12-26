"""
Day 35 - Smart Simple AI Chatbot Engine
Uses scikit-learn TF-IDF + Cosine Similarity for intent matching
plus safe math expression evaluation and contextual small-talk.
Works 100% locally with zero API keys!
"""
from __future__ import annotations

import ast
import datetime
import operator
import random
import re
from typing import Dict, List, Tuple

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

INTENTS: List[Dict] = [
    {
        "tag": "greeting",
        "patterns": [
            "hi", "hello", "hey", "namaste", "good morning", "good evening",
            "good afternoon", "whats up", "howdy", "sup", "hii", "yo"
        ],
        "responses": [
            "Hello! I'm **Nova**, your local AI/ML Assistant. Ask me about Python, Machine Learning, Flask, APIs, math calculations, or the 45-Day Roadmap!",
            "Hey there! Welcome aboard. How can I help you with AI, coding, or your projects today?",
            "Namaste! Ready to build something cool? Ask me anything!"
        ],
    },
    {
        "tag": "goodbye",
        "patterns": [
            "bye", "goodbye", "see you", "later", "exit", "quit", "take care", "good night"
        ],
        "responses": [
            "Goodbye! Keep coding and shipping awesome AI projects.",
            "See you soon! Remember: consistency beats intensity.",
            "Bye! Come back anytime you need help with ML or Python."
        ],
    },
    {
        "tag": "thanks",
        "patterns": ["thank you", "thanks", "thanks a lot", "thx", "awesome thanks", "shukriya"],
        "responses": [
            "You're very welcome! Happy to help.",
            "Anytime! Let me know what you want to explore next.",
            "Glad that helped! Keep building great stuff."
        ],
    },
    {
        "tag": "identity",
        "patterns": [
            "who are you", "what is your name", "what can you do", "help",
            "introduce yourself", "are you an ai", "features"
        ],
        "responses": [
            "I'm **Nova**, a Day-35 NLP Chatbot built using Python, Flask, TF-IDF vectorization, and Cosine Similarity!\n\nI can:\n• Answer AI/ML, Python, Flask & Deployment questions\n• Solve math expressions (e.g. `calc 25 * 48 + 120`)\n• Tell current date & time\n• Share coding jokes & motivation\n• Explain Days 35–45 of your roadmap"
        ],
    },
    {
        "tag": "machine_learning",
        "patterns": [
            "what is machine learning", "explain ml", "types of machine learning",
            "supervised learning", "unsupervised learning", "reinforcement learning",
            "how does ml work", "ml basics"
        ],
        "responses": [
            "**Machine Learning (ML)** teaches computers to learn patterns from data instead of explicit rules.\n\nThree main types:\n1. **Supervised Learning** – labeled data (Regression & Classification)\n2. **Unsupervised Learning** – unlabeled data (Clustering, PCA)\n3. **Reinforcement Learning** – rewards & actions (games, robotics)"
        ],
    },
    {
        "tag": "deep_learning",
        "patterns": [
            "what is deep learning", "neural network", "cnn", "rnn", "tensorflow",
            "pytorch", "activation function", "relu", "sigmoid"
        ],
        "responses": [
            "**Deep Learning** uses multi-layered neural networks to learn complex patterns from images, audio, and text.\n\n• **CNN** → Image recognition (MNIST, Face Mask Detection)\n• **ReLU** → Fast, standard hidden-layer activation\n• **Sigmoid** → Outputs probability between 0 and 1 for binary classification."
        ],
    },
    {
        "tag": "nlp",
        "patterns": [
            "what is nlp", "natural language processing", "tfidf", "cosine similarity",
            "how do you understand me", "how does this chatbot work", "tokenization"
        ],
        "responses": [
            "**NLP (Natural Language Processing)** enables machines to understand human text.\n\nUnder the hood, I convert your message into a **TF-IDF vector** and compute **Cosine Similarity** against my intent library to pick the closest match — fast, explainable, and 100% offline!"
        ],
    },
    {
        "tag": "flask",
        "patterns": [
            "what is flask", "explain flask", "how to create flask app", "flask routes",
            "python web framework", "flask vs fastapi", "flask basics"
        ],
        "responses": [
            "**Flask** is a lightweight Python web framework perfect for deploying ML models.\n\nMinimal example:\n```python\nfrom flask import Flask\napp = Flask(__name__)\n\n@app.route('/')\ndef home():\n    return 'Hello AI World!'\n```"
        ],
    },
    {
        "tag": "api",
        "patterns": [
            "what is an api", "rest api", "ml api", "how to connect model with api",
            "json response", "post request", "endpoint"
        ],
        "responses": [
            "A **REST API** lets any frontend, mobile app, or service send JSON inputs to your ML model (via `POST /api/predict`) and receive JSON predictions back. Check out **Day 37 (`day37_ml_prediction_api`)** for a live interactive Prediction API!"
        ],
    },
    {
        "tag": "streamlit",
        "patterns": [
            "what is streamlit", "deploy ai app", "streamlit deployment",
            "how to run streamlit", "streamlit cloud"
        ],
        "responses": [
            "**Streamlit** turns Python scripts into beautiful interactive data/AI web apps in minutes!\n\nRun Day 40 with:\n`streamlit run day40_streamlit_deployment/app.py`\nPush to GitHub and deploy free on **Streamlit Community Cloud**."
        ],
    },
    {
        "tag": "github",
        "patterns": [
            "what is github", "git commands", "how to push code", "version control",
            "upload project to github", "git commit", "git init"
        ],
        "responses": [
            "**Git & GitHub** track code history and showcase your portfolio.\n\nCore workflow:\n1. `git init`\n2. `git add .`\n3. `git commit -m \"Add AI project\"`\n4. `git branch -M main`\n5. `git push -u origin main`\n\nCheck **Day 41** for an interactive Git Command Generator!"
        ],
    },
    {
        "tag": "roadmap",
        "patterns": [
            "roadmap", "days 35 to 45", "what projects are included",
            "tell me about day 45", "final project", "portfolio"
        ],
        "responses": [
            "Days 35–45 cover the **full production AI lifecycle**:\n• **35:** Simple AI Chatbot\n• **36:** Flask Basics\n• **37:** ML Prediction API\n• **38:** HTML Frontend UI\n• **39:** AI Web App\n• **40:** Streamlit Deployment\n• **41:** GitHub Version Control\n• **42:** AI Project Portfolio\n• **43:** AI Automation Bot\n• **44:** Packaged AI Product\n• **45:** Complete Nexus AI Capstone!"
        ],
    },
    {
        "tag": "joke",
        "patterns": [
            "tell me a joke", "make me laugh", "coding joke", "ai joke", "funny"
        ],
        "responses": [
            "Why did the ML model break up with the dataset? Too many outliers and not enough chemistry!",
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "A SQL query walks into a bar, sees two tables, and asks: 'Can I JOIN you?'"
        ],
    },
    {
        "tag": "motivation",
        "patterns": [
            "motivate me", "inspiration", "feeling stuck", "quote", "encourage me"
        ],
        "responses": [
            "Every senior AI engineer once stared at a `SyntaxError`. Keep shipping one small project every day — you're already building the final stretch of a 45-day roadmap!",
            "Small daily improvements compound into remarkable results. You've got this!"
        ],
    },
    {
        "tag": "python",
        "patterns": [
            "why python for ai", "python tips", "scikit learn", "pandas", "numpy", "joblib"
        ],
        "responses": [
            "Python dominates AI because of its clean syntax and rich ecosystem:\n• **NumPy** → Fast numerical arrays\n• **Pandas** → Data analysis & cleaning\n• **Scikit-Learn** → Classical ML models\n• **Joblib** → Saving/loading trained models\n• **Flask / Streamlit** → Serving & UI"
        ],
    },
    {
        "tag": "hinglish",
        "patterns": [
            "kaise ho", "kya haal hai", "kya kar sakte ho", "bhai", "maza aa gaya", "badhiya"
        ],
        "responses": [
            "Main bilkul badhiya hoon bhai! Batayo aaj kaunsa AI task run karna hai — Chatbot, Flask API, ya Streamlit app?",
            "Sab mast hai! Mujhse Python, ML, GitHub, ya koi math calculation pooch sakte ho."
        ],
    },
]

_SAFE_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def _safe_eval_math(expr: str) -> float:
    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _SAFE_OPS:
            left = _eval(node.left)
            right = _eval(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Exponent too large")
            return _SAFE_OPS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _SAFE_OPS:
            return _SAFE_OPS[type(node.op)](_eval(node.operand))
        raise ValueError("Unsupported expression")

    tree = ast.parse(expr, mode="eval")
    return _eval(tree)


class SimpleAIChatbot:
    """TF-IDF + Cosine Similarity Intent Classifier Chatbot."""

    def __init__(self, threshold: float = 0.22):
        self.threshold = threshold
        self.corpus: List[str] = []
        self.tags: List[str] = []
        self.response_map: Dict[str, List[str]] = {}

        for intent in INTENTS:
            tag = intent["tag"]
            self.response_map[tag] = intent["responses"]
            for p in intent["patterns"]:
                self.corpus.append(p.lower())
                self.tags.append(tag)

        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform(self.corpus)

    def reply(self, message: str) -> Tuple[str, str, float]:
        text = (message or "").strip()
        if not text:
            return "Please type a message so I can help!", "empty", 0.0

        low = text.lower()

        # Check time/date intents directly
        if any(k in low for k in ["what time", "current time", "time now", "samay"]):
            now = datetime.datetime.now().strftime("%I:%M:%S %p")
            return f"The current local time is **{now}**.", "time", 0.99

        if any(k in low for k in ["today's date", "what date", "current date", "aaj ki date"]):
            today = datetime.datetime.now().strftime("%A, %d %B %Y")
            return f"Today is **{today}**.", "date", 0.99

        # Check math calculation
        calc_candidate = None
        if low.startswith(("calc ", "calculate ", "solve ")):
            calc_candidate = text.split(" ", 1)[1]
        elif re.fullmatch(r"[\d\s\+\-\*/\(\)\.%]+", text) and any(c in text for c in "+-*/%"):
            calc_candidate = text

        if calc_candidate:
            try:
                result = _safe_eval_math(calc_candidate.strip())
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                return f"Calculation result: `{calc_candidate.strip()}` = **{result}**", "calculator", 1.0
            except Exception:
                return "Hmm, I couldn't parse that math expression. Try something like `25 * 4 + 10`.", "calculator_error", 0.6

        # TF-IDF similarity matching
        vec = self.vectorizer.transform([low])
        scores = cosine_similarity(vec, self.matrix)[0]
        best_idx = int(scores.argmax())
        best_score = float(scores[best_idx])

        if best_score >= self.threshold:
            tag = self.tags[best_idx]
            answer = random.choice(self.response_map[tag])
            return answer, tag, round(best_score, 3)

        fallback = (
            "I'm not 100% sure about that yet, but I can help with:\n"
            "• **AI / ML / Deep Learning / NLP**\n"
            "• **Flask, REST APIs & Streamlit**\n"
            "• **GitHub & Days 35–45 Roadmap**\n"
            "• **Quick Math** (e.g. `128 * 16`), **Date/Time**, or a **Joke**!"
        )
        return fallback, "fallback", round(best_score, 3)


if __name__ == "__main__":
    bot = SimpleAIChatbot()
    for q in ["hi", "what is machine learning?", "25 * 14 + 50", "tell me a joke"]:
        ans, intent, conf = bot.reply(q)
        print(f"[{intent} {conf:.2f}] {q} -> {ans}")
