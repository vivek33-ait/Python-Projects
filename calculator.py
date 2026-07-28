"""Simple calculator functions."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print("Simple Calculator")
    try:
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        op = input("Enter operator (+, -, *, /): ")

        operations = {
            "+": add,
            "-": subtract,
            "*": multiply,
            "/": divide,
        }

        if op not in operations:
            raise ValueError("Unsupported operator")

        result = operations[op](x, y)
        print(f"Result: {result}")
    except Exception as e:
        print(f"Error: {e}")
