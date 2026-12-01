while True:
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

    except ValueError:
        print("Please enter valid numbers.")

    else:
        operation = input("Choose operation (+, -, *, /): ")

        if operation == "q":
            break

        if operation == "+":
            print(f"Result: {a + b}")

        elif operation == "-":
            print(f"Result: {a - b}")

        elif operation == "*":
            print(f"Result: {a * b}")

        elif operation == "/":
            if b == 0:
                print("Cannot divide by zero.")
            else:
                print(f"Result: {a / b}")

        else:
            print("Invalid operation.")
