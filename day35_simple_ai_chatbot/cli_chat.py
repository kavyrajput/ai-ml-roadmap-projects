"""
Day 35 - Terminal CLI Version of Simple AI Chatbot
Run: python day35_simple_ai_chatbot/cli_chat.py
"""
from chatbot_engine import SimpleAIChatbot


def main():
    bot = SimpleAIChatbot()
    print("=" * 56)
    print("   Nova AI Chatbot (Day 35 - Terminal Edition)")
    print("   Type 'exit' or 'quit' to end the conversation.")
    print("=" * 56)
    while True:
        try:
            user = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nNova: Goodbye!")
            break
        if user.lower() in ("exit", "quit", "bye"):
            reply, _, _ = bot.reply("bye")
            print(f"Nova: {reply}")
            break
        reply, intent, conf = bot.reply(user)
        print(f"Nova [{intent} | {conf:.0%}]: {reply}")


if __name__ == "__main__":
    main()
