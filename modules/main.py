# Main program to import calculator module

import calculator

# Accept two numbers from the user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Perform mathematical operations
print("Addition:", calculator.add(a, b))
print("Subtraction:", calculator.subtract(a, b))
print("Multiplication:", calculator.multiply(a, b))
print("Division:", calculator.divide(a, b))