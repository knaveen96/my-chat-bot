from chatbot import NaveenChatbot 

def main():
    bot = NaveenChatBot()

    print("🤖 Naveen Chatbot. Type 'exit' to quit.\n")
    
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":  
            print("Bot: Goodbye 👋")
            break

        response = bot.ask(user_input)  
        print(f"Bot: {response}\n") 

if __name__ == "__main__":
    main()
