
print("Welcome to PyChat Bot!")
print("I am your simple Python chatbot.")
print("Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if "hello" in user or "hi" in user:
        print("Bot: Hello! How are you?")

    elif "name" in user:
        print("Bot: My name is PyChat Bot.")

    elif "how are you" in user:
        print("Bot: I am doing great! Thanks for asking.")

    elif "help" in user:
        print("Bot: Sure! How can I help you?")

    elif "python" in user:
        print("Bot: Python is a popular programming language.")

    elif "bye" in user or "exit" in user:
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
