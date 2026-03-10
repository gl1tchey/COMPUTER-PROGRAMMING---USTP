def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Division by zero is not allowed.")
    return x / y


OPERATIONS = {
    "1": ("Add", add),
    "2": ("Subtract", subtract),
    "3": ("Multiply", multiply),
    "4": ("Divide", divide),
}


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Try again.")


def get_operation():
    print("Select an operation:")
    for key, (name, _) in OPERATIONS.items():
        print(f"{key}. {name}")

    while True:
        choice = input("Enter choice: ")
        if choice in OPERATIONS:
            return OPERATIONS[choice][1]
        print("Invalid selection.")


def calculate():
    operation = get_operation()
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    result = operation(num1, num2)
    print(f"Result: {result}")


def main():
    while True:
        calculate()

        again = input("Calculate again? (y/n): ").lower()
        if again != "y":
            break


if __name__ == "__main__":
    main()