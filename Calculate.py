history = []

while True:
    print("\n1. Calculate  2. Show history  3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        try:
            a = float(input("First number: "))
            op = input("Operator (+ - * /): ")
            b = float(input("Second number: "))
        except ValueError:
            print("Please enter valid numbers")
            continue

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                print("Cannot divide by zero")
                continue
            result = a / b
        else:
            print("Invalid operator")
            continue

        entry = f"{a} {op} {b} = {result}"
        history.append(entry)
        print("Result:", entry)

    elif choice == "2":
        if history:
            for item in history:
                print(item)
        else:
            print("No history yet")

    elif choice == "3":
        print("Bye!")
        break
