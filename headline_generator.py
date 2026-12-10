import random

subjects = ["Shah Rukh Khan", "A Mumbai cat", "Virat Kohli", "A Dombivli auto driver",
            "Prime Minister", "A group of monkeys", "A software engineer"]
actions = ["launches", "cancels", "dances with", "eats", "declares war on",
           "orders", "celebrates"]
places_things = ["at Red Fort", "a plate of samosa", "inside Mumbai local train",
                 "at Ganga Ghat", "during IPL match", "in parliament", "at Juhu beach"]

print("Welcome to the Fake Headline Generator!")

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_thing = random.choice(places_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_thing}"
    print("\n" + headline)

    again = input("\nGenerate another headline? (yes/no): ").strip().lower()
    if again != "yes":
        print("Thanks for using the Fake Headline Generator!")
        break
