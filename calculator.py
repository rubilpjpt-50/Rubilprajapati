# Ask the user to input two numbers
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")

# Convert inputs to float first, then to integer
num1 = int(float(num1))
num2 = int(float(num2))

# Display the converted integers
print(f"\nConverted to integers: {num1}, {num2}\n")

# Perform and print calculations
print("Results:")
print(f"Sum (+): {num1 + num2}")
print(f"Difference (-): {num1 - num2}")
print(f"Multiplication (*): {num1 * num2}")

# Handle division by zero
if num2 != 0:
    print(f"Division (/): {num1 / num2}")
    print(f"Modulus (%): {num1 % num2}")
    print(f"Integer Division (//): {num1 // num2}")
else:
    print("Division (/): Error - Division by zero")
    print("Modulus (%): Error - Division by zero")
    print("Integer Division (//): Error - Division by zero")

print(f"Power (**): {num1 ** num2}")