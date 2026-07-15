"""
Name: Rutuja Bhavar
Project: Personal Information Manager

Description:
A simple Python program that stores personal information,
accepts user input, validates it, and displays the information
in a formatted manner.
"""

# ==========================================
# Welcome Message
# ==========================================

print("=" * 50)
print("      PERSONAL INFORMATION MANAGER")
print("=" * 50)
print()

# ==========================================
# Store Personal Information
# ==========================================

name = "Rutuja Bhavar"
age = 20
city = "Aurangabad"
hobby = "Programming"

# Calculate age in months
age_in_months = age * 12

# ==========================================
# Get User Input
# ==========================================

print("Please enter the following details:")
print("-" * 50)

favorite_food = input("Enter your favorite food: ").strip()

while favorite_food == "":
    print("Favorite food cannot be empty.")
    favorite_food = input("Enter your favorite food: ").strip()

favorite_color = input("Enter your favorite color: ").strip()

while favorite_color == "":
    print("Favorite color cannot be empty.")
    favorite_color = input("Enter your favorite color: ").strip()

# ==========================================
# Display Information
# ==========================================

print()
print("=" * 50)
print("           YOUR INFORMATION")
print("=" * 50)

print(f"Name           : {name}")
print(f"Age            : {age} years")
print(f"Age in Months  : {age_in_months}")
print(f"City           : {city}")
print(f"Hobby          : {hobby}")

print("-" * 50)

print(f"Favorite Food  : {favorite_food.title()}")
print(f"Favorite Color : {favorite_color.title()}")

print("=" * 50)

# ==========================================
# Goodbye Message
# ==========================================

print("Thank you for using Personal Information Manager!")
print("Have a great day!")
print("=" * 50)