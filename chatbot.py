
# CodeAlpha - Basic Chatbot

def chatbot():
    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("Hello! I am your chatbot.")
    print("You can type hello, how are you, or bye.")
    print("--------------------------------")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! How can I help you?")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "what is your name":
            print("Bot: I am a simple Python chatbot.")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

# Start chatbot
chatbot()
