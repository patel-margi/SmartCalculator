import math

history = []

while True:
    print("\n" + "=" * 40)
    print("        SMART CALCULATOR")
    print("=" * 40)

    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (^)")
    print("7. Square Root")
    print("8. View History")
    print("9. Exit")

    try:
        choice = int(input("\nEnter your choice (1-9): "))

        if choice == 9:
            print("\nThank you for using Smart Calculator!")
            break

        elif choice == 8:
            if history:
                print("\nCalculation History")
                print("-" * 30)
                for item in history:
                    print(item)
            else:
                print("No history available.")
            continue

        elif choice == 7:
            num = float(input("Enter Number: "))
            if num < 0:
                print("Square root of negative number is not possible.")
            else:
                result = math.sqrt(num)
                print("Result =", result)
                history.append(f"√{num} = {result}")
            continue

        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))

        if choice == 1:
            result = num1 + num2
            operation = "+"

        elif choice == 2:
            result = num1 - num2
            operation = "-"

        elif choice == 3:
            result = num1 * num2
            operation = "*"

        elif choice == 4:
            if num2 == 0:
                print("Division by zero is not allowed.")
                continue
            result = num1 / num2
            operation = "/"

        elif choice == 5:
            result = num1 % num2
            operation = "%"

        elif choice == 6:
            result = num1 ** num2
            operation = "^"

        else:
            print("Invalid Choice!")
            continue

        print("Result =", result)
        history.append(f"{num1} {operation} {num2} = {result}")

    except ValueError:
        print("Please enter valid numbers only.")