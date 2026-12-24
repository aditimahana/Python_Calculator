from art import logo

def add(n1, n2):
    return n1 + n2

# TODO 1: Write out the other 3 functions - subtract, multiply and divide.
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

# TODO 2: Add these 4 functions into a dictionary as the values. Keys = "+", "-", "*", "/".

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

# TODO 3: Use the dictionary operations to perform the calculations.Multiple 4*8 using the dictionary.
# print(operations["*"](4, 8))

def calculator():
    print(logo)
    number1 = float(input("What's the first number?"))

    should_accumulate = True

    while should_accumulate:
        for key in operations:
            print(key)
        operation = input("Pick an operation: ")
        number2 = float(input("What's the second number?"))

        result = operations[operation](number1, number2)
        print(f"{number1} {operation} {number2} = {result}")

        go_again = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ")
        if go_again == "y":
            number1 = result
        else:
            print("\n" * 100)
            calculator()
calculator()
