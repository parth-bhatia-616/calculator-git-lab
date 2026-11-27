"""Simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return round(a / b, 2)


if __name__ == "__main__":
    print("Simple Calculator")
    print(add(2, 3), subtract(5, 2), multiply(4, 3), divide(10, 3))
    try:
        divide(5, 0)
    except ValueError as err:
        print("Error:", err)
