# Ask for user input
name = input("Enter your name: ")
age = input("Enter your age: ")
height = float(input("Enter your height in feet: "))
country = input("Enter your country: ")

# Format and process the input
name_upper = name.upper()
nickname = (name[:2] + name[-2:]).upper()
height_rounded = round(height, 2)
country_capitalized = country.capitalize()

# Print the formatted output
print(f"\nHello {name_upper}")
print(f"You are {age} years old.")
print(f"Your height is {height_rounded:.2f} feet.")
print(f"You are from {country_capitalized}.")
print(f"Your nickname is {nickname}")
