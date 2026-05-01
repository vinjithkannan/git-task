name = input("What is your name? ")
age = int(input("How old are you? "))

# Using f-strings (available in Python 3.6+)
print(f"Hi {name}, next year you will be {age + 1} years old!")

def calculate_area(radius):
    """Calculates the area of a circle."""
    pi = 3.14159
    return pi * (radius ** 2)

r = float(input("Enter radius: "))
print(f"The area is: {calculate_area(r)}")


fruits = ["Apple", "Banana", "Cherry"]

# Adding an item to the list
fruits.append("Orange")

# Iterating with index using enumerate
for index, fruit in enumerate(fruits):
    print(f"Fruit #{index + 1}: {fruit}")

print("incorrect code");

print("commit and revert")
