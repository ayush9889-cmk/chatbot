# Rule-based chatbot using if-else

print("🤖 Bot: Hi! I am your Rule-based Chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    # Exit Conditions
    if "bye" in user_input:
        print("🤖 Bot: Goodbye! Have a nice day! 😊")
        break

    # Greetings
    elif any(word in user_input for word in ["hi", "hello", "hey"]):
        print("🤖 Bot: Hello there! How can I assist you today?")
    
    # Asking name
    elif "your name" in user_input:
        print("🤖 Bot: My name is RuleBot, and I follow strict rules! 📜")
    
    # Asking about bot's condition
    elif "how are you" in user_input:
        print("🤖 Bot: I’m functioning perfectly within my code boundaries! 🚀")
    
    # Time related
    elif "time" in user_input:
        from datetime import datetime
        print(f"🤖 Bot: The current time is {datetime.now().strftime('%H:%M:%S')}")
    
    # Date related
    elif "date" in user_input:
        from datetime import datetime
        print(f"🤖 Bot: Today's date is {datetime.now().strftime('%Y-%m-%d')}")
        
    elif "Owner" in user_input:
        print("Ayush Singh")    
    
    # Help keyword
    elif "help" in user_input:
        print("🤖 Bot: I can respond to greetings, tell you the time/date, and talk about myself.")
    
    # Fallback
    else:
        print("🤖 Bot: Sorry, I don't have a rule for that yet. 🤔")
