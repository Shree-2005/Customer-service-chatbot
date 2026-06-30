# chatbot.py

responses = {
    "hello": "Hello! Welcome to Customer Support.",
    "hi": "Hi! How can I help you?",
    "price": "Our products start from ₹499.",
    "delivery": "Delivery usually takes 3-5 business days.",
    "refund": "Refunds are processed within 5-7 working days.",
    "payment": "We accept UPI, Debit Card, Credit Card and Net Banking.",
    "contact": "Email: support@example.com\nPhone: +91-9876543210"
}


def chatbot():
    print("=" * 40)
    print("Customer Service Chatbot")
    print("Type 'exit' to quit.")
    print("=" * 40)

    while True:
        query = input("\nYou : ").lower()

        if query == "exit":
            print("Bot : Thank you! Visit again.")
            break

        found = False

        for key in responses:
            if key in query:
                print("Bot :", responses[key])
                found = True
                break

        if not found:
            print("Bot : Sorry, I couldn't understand your query.")


chatbot()
