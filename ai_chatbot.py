def chatbot():
    print("AI Chatbot: Hello! Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()

        if user_input == "bye":
            print("AI Chatbot: Goodbye!")
            break

        elif "hello" in user_input or "hi" in user_input:
            print("AI Chatbot: Hi there! How can I help you?")

        elif "name" in user_input:
            print("AI Chatbot: I am your simple AI chatbot.")

        elif "how are you" in user_input:
            print("AI Chatbot: I'm just code, but I'm doing great!")

        else:
            print("AI Chatbot: Sorry, I don't understand that.")

if __name__ == "__main__":
    chatbot()