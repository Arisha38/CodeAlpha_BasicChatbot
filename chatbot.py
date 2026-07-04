"""
CodeAlpha Python Internship - Task 4
Basic Chatbot

A simple rule-based chatbot that responds to predefined user inputs.

Concepts used: if-elif, functions, loops, input/output
"""

import random
from datetime import datetime


def get_response(user_input):
    """Return a chatbot reply based on simple rule matching."""
    text = user_input.lower().strip()

    # Greetings
    if text in ["hello", "hi", "hey"]:
        return random.choice(["Hi there!", "Hello!", "Hey! How can I help you?"])

    # How are you
    elif "how are you" in text:
        return "I'm fine, thanks! How about you?"

    # Name
    elif "your name" in text:
        return "I'm a simple chatbot built for the CodeAlpha internship!"

    # Time
    elif "time" in text:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    # Help
    elif text in ["help", "what can you do"]:
        return ("I can respond to greetings, tell you the time, and chat a bit. "
                "Try saying 'hello', 'how are you', or 'bye'.")

    # Thanks
    elif "thank" in text:
        return "You're welcome!"

    # Farewell
    elif text in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a great day!"

    # Fallback for anything not understood
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can do."


def chat():
    print("=" * 45)
    print("Simple Rule-Based Chatbot")
    print("Type 'bye' to end the conversation.")
    print("=" * 45)

    while True:
        user_input = input("\nYou: ")
        response = get_response(user_input)
        print(f"Bot: {response}")

        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break


if __name__ == "__main__":
    chat()
