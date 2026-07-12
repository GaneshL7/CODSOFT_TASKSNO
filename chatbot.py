from datetime import datetime

print("====================================")
print("      Rule Based Chatbot")
print("====================================")
print("Type 'bye' to stop the chatbot.\n")

while True:

    message = input("You : ")
    message = message.lower()

    if message == "hi" or message == "hello" or message == "hey":
        print("Bot : Hi! How are you?")

    elif "how are you" in message:
        print("Bot : I am doing well. Thanks for asking!")

    elif "your name" in message:
        print("Bot : My name is CodeBot.")

    elif "who made you" in message or "who created you" in message:
        print("Bot : I was created using Python for the CodSoft Internship.")

    elif "time" in message:
        current_time = datetime.now().strftime("%I:%M %p")
        print("Bot :", current_time)

    elif "date" in message:
        today = datetime.now().strftime("%d-%m-%Y")
        print("Bot :", today)

    elif "ai" in message:
        print("Bot : AI stands for Artificial Intelligence.")

    elif "python" in message:
        print("Bot : Python is a simple and powerful programming language.")

    elif "joke" in message:
        print("Bot : Why did the computer go to the doctor? Because it caught a virus!")

    elif "motivate" in message or "motivation" in message:
        print("Bot : Believe in yourself. Every expert was once a beginner.")

    elif "thank you" in message or "thanks" in message:
        print("Bot : You're welcome!")

    elif message == "bye":
        print("Bot : Goodbye! Have a great day.")
        break

    else:
        print("Bot : Sorry, I don't understand that. Please ask something else.")