import datetime
import random

responses = {
    "hello": ["Hello! How can I help you?", "Hi there!", "Hey! Nice to see you."],
    "how are you": ["I'm doing great, thanks for asking!", "All good! How about you?"],
    "your name": ["I'm SmartChat Box, your Python assistant."],
    "python": ["Python is a popular programming language used in web, data, AI and DevOps."],
    "devops": ["DevOps combines development and operations using tools like Git, Docker and CI/CD."],
    "joke": ["Why do programmers prefer dark mode? Because light attracts bugs!",
             "Why did the computer go to the doctor? It had a virus!"],
    "thank": ["You're welcome!", "Happy to help!"],
}

print("SmartChat Box: Hi! Ask me something. Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower().strip()

    if user == "bye":
        print("SmartChat Box: Goodbye! Have a nice day.")
        break
    elif "time" in user:
        now = datetime.datetime.now().strftime("%I:%M %p")
        print("SmartChat Box: The current time is", now)
    elif "date" in user:
        today = datetime.date.today().strftime("%d %B %Y")
        print("SmartChat Box: Today's date is", today)
    elif user.startswith("calculate"):
        try:
            expression = user.replace("calculate", "").strip()
            allowed = "0123456789+-*/(). "
            if all(ch in allowed for ch in expression):
                print("SmartChat Box: The answer is", eval(expression))
            else:
                print("SmartChat Box: Please use only numbers and + - * /")
        except Exception:
            print("SmartChat Box: Sorry, I couldn't calculate that.")
    else:
        for keyword, replies in responses.items():
            if keyword in user:
                print("SmartChat Box:", random.choice(replies))
                break
        else:
            print("SmartChat Box: Sorry, I don't understand that yet. Try asking about Python, DevOps, time, date, or a joke!")
