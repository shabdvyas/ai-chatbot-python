# ai-chatbot-python

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

A simple Python AI chatbot with a working rule-based engine and a clean structure ready to connect to an AI API.

## What it does

- Answers common questions with a rule-based response engine (greetings, help, about, time, jokes and more)
- Falls back gracefully when it does not understand, with helpful suggestions
- Keeps conversation history in memory during a session
- Includes a clearly marked `get_ai_response()` hook where you can plug in an AI API (for example OpenAI or another provider) without rewriting the chat loop

## How to run it

Requires Python 3.10 or newer. No extra packages are needed for the rule-based mode.

```bash
git clone https://github.com/shabdvyas/ai-chatbot-python.git
cd ai-chatbot-python
python main.py
```

Then type a message and press Enter. Type `help` to see what the bot can do, or `quit` to exit.

Example:

```text
You: hello
Bot: Hello! I'm your Python AI chatbot. Type 'help' to see what I can do.
You: who are you
Bot: I'm a simple Python chatbot built by Shabd Vyas, an AI Engineer.
```

## Project structure

```text
ai-chatbot-python/
  main.py      # chat loop, rule-based engine and AI API hook
  README.md    # this file
```

## Connecting an AI API

Open `main.py` and implement `get_ai_response(user_message, history)`. Set your API key as an environment variable (for example `AI_API_KEY`) and return the model's reply. The chat loop already calls this function first and falls back to the rule-based engine if it returns `None`.

## Author

Shabd Vyas — AI Engineer
- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas


## More example conversations

```text
You: what time is it
Bot: It's 6:45 PM.
You: tell me a joke
Bot: Why do programmers prefer dark mode? Because light attracts bugs.
You: about
Bot: I was built by Shabd Vyas, an AI Engineer who builds AI tools and agents.
You: quit
Bot: Goodbye! Thanks for chatting.
```
