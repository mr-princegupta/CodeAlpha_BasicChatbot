def get_response(message):
    """Return a predefined response for a supported user message."""
    message = message.strip().lower()

    if message in ("hello", "hi", "hey"):
        return "Hi! How can I help you?"
    elif message in ("how are you", "how are you?"):
        return "I'm fine, thanks! How are you?"
    elif message in ("what is your name", "what is your name?"):
        return "I'm CodeAlpha Bot, a simple Python chatbot."
    elif message in ("help", "what can you do"):
        return "You can say hello, ask how I am, ask my name, or say bye."
    elif message in ("bye", "exit", "quit"):
        return "Goodbye! Have a great day!"
    elif message in ("what is python", "what is python?"):
        return "Python is a high-level, interpreted programming language known for its readability and versatility."
    elif message in ("who made you", "who created you"):
        return "I was created by a Prince Gupta."
    else:
        return "Sorry, I don't understand that yet. Type 'help' to see what I can answer."


def main():
    print("=== BASIC CHATBOT ===")
    print("Chat with the bot. Type 'bye' to end the conversation.")

    while True:
        user_message = input("\nYou: ")
        response = get_response(user_message)
        print("Bot:", response)

        if user_message.strip().lower() in ("bye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()
