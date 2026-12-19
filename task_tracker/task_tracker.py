def calculator():
    print("Simple Calculator")

    while True:
        try:
            num1 = float(input("Enter the first number: "))
            operator = input("Enter an operator (+, -, *, /): ").strip()
            num2 = float(input("Enter the second number: "))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero.")
                    continue
                result = num1 / num2
            else:
                print("Error: Invalid operator.")
                continue

            print(f"Result: {result}")
        except ValueError:
            print("Error: Please enter valid numbers.")

        again = input("Calculate again? (y/n): ").strip().lower()
        if again != "y":
            break


if __name__ == "__main__":
    calculator()
