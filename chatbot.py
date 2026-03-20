import random

def get_response(message):
    """
    Returns a response based on user input.
    """
    greetings = ["hello", "hi", "hey"]
    farewells = ["bye", "goodbye", "howdy", "see you", "take care"]
    compliments = ["nice", "great", "awesome", "cool"]

    message = message.lower()

    if any(word in message for word in greetings):
        return "Hello! How can I help you today?"
    elif any(word in message for word in farewells):
        return "Goodbye! Have a nice day."
    elif any(word in message for word in compliments):
        return "Thank you! I am here to assist you."
    else:
        return "I am sorry, I don't understand that. Can you please rephrase?"


def main():
    print("Chatbot: Hello! I am your simple chatbot. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() == 'bye':
            print("Chatbot: Goodbye! Have a great day!")
            break

        response = get_response(user_input)
        print("Chatbot:", response)


if __name__ == "__main__":
    main()