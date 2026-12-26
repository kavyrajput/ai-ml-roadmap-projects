"""
Day 35 - Simple AI Chatbot (Flask Web UI)
Run: python day35_simple_ai_chatbot/app.py
URL: http://127.0.0.1:5035
"""
import datetime
from flask import Flask, jsonify, render_template, request
from chatbot_engine import SimpleAIChatbot

app = Flask(__name__)
bot = SimpleAIChatbot()


@app.after_request
def add_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST", "OPTIONS"])
def chat():
    if request.method == "OPTIONS":
        return ("", 204)
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    reply, intent, confidence = bot.reply(message)
    return jsonify({
        "reply": reply,
        "intent": intent,
        "confidence": confidence,
        "timestamp": datetime.datetime.now().strftime("%I:%M %p"),
    })


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "service": "Day 35 Simple AI Chatbot"})


if __name__ == "__main__":
    print("Day 35 AI Chatbot running at http://127.0.0.1:5035")
    app.run(host="127.0.0.1", port=5035, debug=False)
