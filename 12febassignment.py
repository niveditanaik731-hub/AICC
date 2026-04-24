# Smart Input Program
# Assignment Date: 12/02/2026

# Taking inputs from the user
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

# Categorizing age
if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior"

# Printing personalized message
print(f"Hello {name}! You are {age} years old, categorized as a {category}.")
print(f"It's wonderful that you enjoy {hobby}!")
