# Chatbot-using-Python
# Python Chatbot

A simple console-based chatbot built in Python. No external dependencies required.

## Features
- Pattern matching for common greetings, questions, and farewells.
- Random responses for variety.
- Extensible response dictionary.

## How to Run
1. Open terminal/command prompt **(PowerShell on Windows)**.
2. From Desktop: `cd "C:/Users/itsme/Desktop/python-chatbot"; python main.py`
3. Or navigate first: `cd C:/Users/itsme/Desktop/python-chatbot` then `python main.py`

## Example Interactions
```
Chatbot (BLACKBOXAI Bot) started! Type 'bye' to exit.
--------------------------------------------------
You: hello
Bot: Hello! How can I help you today?

You: what is the weather
Bot: I'm not connected to weather services, but I hope it's nice where you are! ☀️

You: tell me a joke
Bot: Why did the programmer quit? Too much bytecode! 😂

You: ai engineer
Bot: Awesome career choice! Start with Python, then TensorFlow/PyTorch. Practice on Kaggle!

You: bye
Bot: Goodbye! Have a great day!
```

## Customization
- Edit `responses` dictionary in `main.py` to add more patterns and replies.
- Use regex for advanced matching.
