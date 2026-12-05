"""Simple Python AI chatbot.

A working rule-based chatbot with a clean hook for an AI API.
Run: python main.py
"""

import os
import random
import re
from datetime import datetime


def get_ai_response(user_message, history):
    """Hook for an AI API. Return a reply string, or None to fall back."""
    api_key = os.environ.get("AI_API_KEY")
    if not api_key:
        return None
    # TODO: connect your AI API here and return its reply.
    return None


JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why did the developer go broke? Because he used up all his cache.",
    "There are only 10 types of people: those who understand binary and those who do not.",
]


def rule_based_response(user_message):
    text = user_message.strip().lower()
    if not text:
        return "Please type something, or type 'help' to see what I can do."
    if re.search(r"\b(hello|hi|hey|namaste)\b", text):
        return "Hello! I'm your Python AI chatbot. Type 'help' to see what I can do."
    if "help" in text:
        return (
            "I can chat about greetings, tell you the time, share a joke, "
            "and answer questions about my author. Try: 'who are you', "
            "'what time is it', 'tell me a joke', or 'who made you'."
        )
    if "who are you" in text or "your name" in text:
        return "I'm a simple Python chatbot built by Shabd Vyas, a Junior AI Engineer."
    if "who made you" in text or "author" in text or "creator" in text:
        return "I was built by Shabd Vyas. Visit https://shabdvyas.in to learn more."
    if "time" in text:
        return f"The current time is {datetime.now().strftime('%I:%M %p')} on {datetime.now().strftime('%d %B %Y')}."
    if "joke" in text:
        return random.choice(JOKES)
    if "thank" in text:
        return "You're welcome! Happy to help."
    if re.search(r"\b(bye|goodbye|quit|exit)\b", text):
        return "Goodbye! Thanks for chatting."
    if "python" in text:
        return "Python is my favourite language for building AI tools and agents."
    if "ai" in text or "artificial intelligence" in text:
        return "AI is what I am learning to build — tools and agents that help people."
    return (
        "I'm still learning and I don't understand that yet. "
        "Try 'help' to see what I can do, or connect an AI API in get_ai_response() to make me smarter."
    )


def main():
    print("Python AI Chatbot — type 'help' for options, 'quit' to exit.")
    history = []
    while True:
        try:
            user_message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break
        if user_message.strip().lower() in {"quit", "exit", "bye"}:
            print("Bot: Goodbye! Thanks for chatting.")
            break
        reply = get_ai_response(user_message, history)
        if reply is None:
            reply = rule_based_response(user_message)
        print(f"Bot: {reply}")
        history.append((user_message, reply))


if __name__ == "__main__":
    main()
