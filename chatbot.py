import random

# Store user data
user_data = {
    "name": None
}

# Intent patterns
intents = {
    "greeting": ["hi", "hello", "hey"],
    "name": ["my name is", "i am"],
    "product": ["product", "items", "sell"],
    "price": ["price", "cost", "rate"],
    "delivery": ["delivery", "shipping"],
    "payment": ["payment", "pay"],
    "bye": ["bye", "exit", "quit"]
}

# Responses
responses = {
    "greeting": ["Hello!", "Hi there!", "Hey! How can I help you?"],
    "product": ["We offer electronics, clothes, and accessories."],
    "price": ["Prices depend on the product. Please tell me the item."],
    "delivery": ["Delivery takes 3-5 days."],
    "payment": ["We accept UPI, cards, and net banking."],
    "unknown": ["Sorry, I didn't understand that.",
                "Can you rephrase?",
                "I'm still learning!"]
}


# Detect intent
def detect_intent(user_input):
    for intent, keywords in intents.items():
        for word in keywords:
            if word in user_input:
                return intent
    return "unknown"


# Chatbot
def chatbot():
    print("🤖 Chatbot: Hello! Welcome! What's your name?")

    while True:
        user_input = input("You: ").lower()

        intent = detect_intent(user_input)

        # Handle name
        if intent == "name":
            name = user_input.replace("my name is", "").replace("i am", "").strip()
            user_data["name"] = name
            print(f"🤖 Chatbot: Nice to meet you, {name.capitalize()}!")

        elif intent == "greeting":
            if user_data["name"]:
                print(f"🤖 Chatbot: Hello {user_data['name'].capitalize()}! 😊")
            else:
                print("🤖 Chatbot:", random.choice(responses["greeting"]))

        elif intent == "product":
            print("🤖 Chatbot:", random.choice(responses["product"]))

        elif intent == "price":
            print("🤖 Chatbot:", random.choice(responses["price"]))

        elif intent == "delivery":
            print("🤖 Chatbot:", random.choice(responses["delivery"]))

        elif intent == "payment":
            print("🤖 Chatbot:", random.choice(responses["payment"]))

        elif intent == "bye":
            print("🤖 Chatbot: Goodbye! Have a nice day 😊")
            break

        else:
            print("🤖 Chatbot:", random.choice(responses["unknown"]))


# Run chatbot
chatbot()
