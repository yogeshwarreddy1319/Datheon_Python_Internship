"""
Task 4: Rule-Based Interactive Terminal Assistant / Chatbot
A simple multi-intent chatbot using Python functions and keyword matching.
"""

from datetime import datetime

def normalize(message: str) -> str:
    """Clean user input to make matching more reliable."""
    return " ".join(message.lower().strip().split())

def get_response(message: str) -> str:
    text = normalize(message)

    if not text:
        return "Please type something so I can help."

    # Greetings
    if any(word in text.split() for word in ("hello", "hi", "hey", "namaste")):
        return "Hello! I am PyAssist. How can I help you today?"

    # Identity / capabilities
    if "your name" in text or "who are you" in text:
        return "I am PyAssist, a beginner-friendly rule-based Python chatbot."

    if "help" in text or "what can you do" in text:
        return (
            "I can respond to greetings, tell the time and date, share a study tip, "
            "give a motivation message, and explain my commands. Type 'menu' to see options."
        )

    if "menu" in text or "commands" in text:
        return (
            "Available intents:\n"
            "- greeting: hi / hello\n"
            "- time: what time is it?\n"
            "- date: today's date\n"
            "- study: give me a study tip\n"
            "- motivation: motivate me\n"
            "- about: who are you?\n"
            "- help: show help\n"
            "- exit: close the chatbot"
        )

    # Time and date
    if "time" in text:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."

    if "date" in text or "today" in text:
        return f"Today's date is {datetime.now().strftime('%d %B %Y')}."

    # Study and motivation
    if "study" in text or "learn" in text:
        return "Study one small topic at a time, practise it, and revise what you learned."

    if "motivat" in text or "inspire" in text:
        return "Progress comes from consistent practice. Keep taking one useful step at a time."

    if "python" in text:
        return "Python is a readable programming language used for automation, data work, web apps, and more."

    if "thank" in text:
        return "You're welcome! Happy learning."

    return "I am not sure I understood that. Type 'help' or 'menu' to see what I can do."

def main() -> None:
    print("=" * 52)
    print("                 PyAssist Chatbot")
    print("        A Rule-Based Terminal Assistant")
    print("=" * 52)
    print("Type 'help' or 'menu' for commands. Type 'exit' to quit.\n")

    while True:
        try:
            user_message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nPyAssist: Goodbye! Keep learning.")
            break

        command = normalize(user_message)
        if command in {"exit", "quit", "bye"}:
            print("PyAssist: Goodbye! Have a great day.")
            break

        print(f"PyAssist: {get_response(user_message)}\n")

if __name__ == "__main__":
    main()
