def calculator():
    print("Mathematical Calculator")
    while True:
        try:
            num1 = float(input("Enter first number (or '0' to exit): "))
            op = input("Enter operator (+, -, *, /, ^, %): ")
            num2 = float(input("Enter second number: "))

            if op == '+': result = num1 + num2
            elif op == '-': result = num1 - num2
            elif op == '*': result = num1 * num2
            elif op == '/': 
                result = num1 / num2 if num2 != 0 else "Error: Div by 0"
            elif op == '^': result = num1 ** num2
            elif op == '%': result = num1 % num2
            else: result = "Invalid Operator"

            print(f"Result: {result}")
            
            choice = input("\nPress 'C' to clear/continue, or any key to exit: ")
            if choice.upper() != 'C':
                break
        except ValueError:
            print("Invalid input. Please enter numbers.")

calculator()
