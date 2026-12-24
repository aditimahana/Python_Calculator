# Python Calculator 🧮

A command-line calculator developed as part of **Day 10 of Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp**.

## 📌 Overview

The Python Calculator is an interactive arithmetic application that performs four fundamental mathematical operations: addition, subtraction, multiplication and division.

Users can enter two numbers, select an operation and receive an immediate result. They can also continue calculating using the previous result or start a completely new calculation.

The project demonstrates how functions and dictionaries can work together to create reusable, organised and interactive Python programs.

## ⚙️ How It Works

1. **Display Interface:** Prints an ASCII calculator logo when the program starts.
2. **User Input:** Requests the first number from the user.
3. **Select Operation:** Displays the available arithmetic operators.
4. **Perform Calculation:** Uses a dictionary to access and execute the corresponding mathematical function.
5. **Display Result:** Prints the calculation and its result.
6. **Continue or Restart:** Allows users to continue calculating with the previous result or start a new calculation.

## ➗ Supported Operations

| Operator | Operation | Function |
|---|---|---|
| `+` | Addition | `add()` |
| `-` | Subtraction | `subtract()` |
| `*` | Multiplication | `multiply()` |
| `/` | Division | `divide()` |

## 💻 Skills & Concepts Learned

- **Functions:** Defining reusable functions with parameters and return values.
- **Dictionaries:** Mapping arithmetic operators to their corresponding functions.
- **Higher-Order Functions:** Storing and accessing functions as dictionary values.
- **Loops:** Using `while` and `for` loops to manage repeated calculations.
- **Conditional Logic:** Controlling whether calculations continue or restart.
- **User Input:** Collecting and converting numerical input using `float()`.
- **Recursion:** Calling the calculator function again to restart the application.
- **Return Statements:** Returning calculation results for further use.
- **String Formatting:** Displaying calculations using f-strings.
- **Modules:** Importing the calculator logo from an external module.

## 🧠 Technical Breakdown

### 1. Function-Based Arithmetic

Each mathematical operation is defined as an independent function.

```python
def add(n1, n2):
    return n1 + n2
```

This makes each operation reusable and keeps the calculation logic organised.

### 2. Dictionary-Based Function Mapping

The operations dictionary associates each mathematical operator with its corresponding function.

```python
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
```

The program can then execute a function dynamically using the selected operator:

```python
result = operations[operation](number1, number2)
```

### 3. Continuous Calculations

A `while` loop allows users to continue performing calculations without restarting the entire application.

The previous result can become the first number in the next calculation.

### 4. Recursive Restart

The calculator function calls itself when the user chooses to start a new calculation, allowing the application to restart with a fresh set of inputs.

## 🚀 Running the Program

1. Ensure Python is installed on your computer.
2. Clone or download this repository.
3. Open the project in your preferred Python IDE.
4. Run the main Python program.
5. Enter two numbers and select an arithmetic operation.
6. Choose whether to continue calculating or start again.

## 🌱 Future Improvements

- Add input validation for unsupported operators and invalid numerical inputs.
- Handle division by zero.
- Replace recursive restarts with a loop to avoid unnecessary function calls.
- Add exponentiation and other mathematical operations.
- Improve the interface with clearer formatting.
- Add calculation history.
- Introduce a graphical user interface (GUI).

## 📚 Learning Source

**Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp — Day 10.**

This project was completed as part of my journey towards developing stronger Python programming fundamentals, understanding function-based design and building interactive command-line applications.
