def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user in ["hello", "hi", "hey"]:
            print("🤖 Chatbot: Hello! How can I help you?")

        elif "your name" in user:
            print("🤖 Chatbot: I am a Rule-Based Chatbot.")

        elif "how are you" in user:
            print("🤖 Chatbot: I am doing well. Thank you!")

        elif "course" in user:
            print("🤖 Chatbot: I can help you with information about courses.")

        elif "python" in user:
            print("🤖 Chatbot: Python is a popular programming language used in AI and web development.")

        elif "thank you" in user or "thanks" in user:
            print("🤖 Chatbot: You're welcome!")

        elif user in ["bye", "exit"]:
            print("🤖 Chatbot: Goodbye! Have a great day.")
            break

        else:
            print("🤖 Chatbot: Sorry, I don't understand that.")

chatbot()