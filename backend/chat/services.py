def generate_bot_response(user_message):
    
    message = user_message.lower().strip()

    if not message:
        return "Plese enter a message so I can assist you."
    if "hello" in message or "hi" in message:
        return "Hello! How can I help you today?"
    if 'help' in message:
        return "I can respond to greetings and basic questions. Try asking something simple."
    if "your name" in message:
        return 'I am a simple rule-based chat assistant.'
    if 'bye' in message or 'goodbye' in message:
        return "Goodbye! Have a great day!"
    return "I'm sorry, I don't understand your message. Can you please rephrase?"

    
    