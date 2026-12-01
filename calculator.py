import os 

while True:
    operation = input("Choose (+, -, *, /), h for history, q to quit: ")

    if operation == "q":
        break

    if operation == "h":
        if os.path.exists("history.txt"):
           with open("history_backup.txt", "r") as file:
             content = file.read()

           if content:
            print(content)
           else:
            print("History is empty.")

    else:
        print("No history file found.")

    continue

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

    except ValueError:
        print("Please enter valid numbers.")
        continue

    if operation == "+":
        result = a + b

    elif operation == "-":
        result = a - b

    elif operation == "*":
        result = a * b

    elif operation == "/":
        if b == 0:
            print("Cannot divide by zero.")
            continue
        result = a / b

    else:
        print("Invalid operation.")
        continue

    print(f"Result: {result}")

    with open("history.txt", "a") as file:
        file.write(f"{a} {operation} {b} = {result}\n")
