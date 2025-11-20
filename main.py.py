# ======================================================
#                 PYTHON PRACTICE 
print("\n===========================")
print(" 1. PRINT & VARIABLES")
print("===========================")

city = "Lahore"
temperature = 32

print("City:", city)
print("Temperature:", temperature, "°C")
print("-" * 50)

# Exercise:
# Create 2 variables: country, capital — and print them.

# ANSWER:
country = "Pakistan"
capital = "Islamabad"
print("Exercise Answer → Country:", country, ", Capital:", capital)
print("-" * 50)



# ======================================================
print("\n===========================")
print(" 2. IF / ELSE PRACTICE")
print("===========================")

marks = 85

if marks >= 80:
    print("Grade: A")
else:
    print("Grade: B or below")
print("-" * 50)

# Exercise:
# Check if a number is positive, negative or zero.

# ANSWER:
num = -4
if num > 0:
    print("Exercise Answer → Positive")
elif num < 0:
    print("Exercise Answer → Negative")
else:
    print("Exercise Answer → Zero")
print("-" * 50)



# ======================================================
print("\n===========================")
print(" 3. FOR LOOP")
print("===========================")

for i in range(1, 4):
    print("Loop run:", i)
print("-" * 50)

# Exercise:
# Print even numbers from 2 to 10.

# ANSWER:
print("Exercise Answer → Even numbers from 2 to 10:")
for i in range(2, 11, 2):
    print(i)
print("-" * 50)



# ======================================================
print("\n===========================")
print(" 4. WHILE LOOP")
print("===========================")

count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1
print("Start!")
print("-" * 50)

# Exercise:
# Print numbers 1 to 5 using while loop.

# ANSWER:
print("Exercise Answer → 1 to 5:")
x = 1
while x <= 5:
    print(x)
    x += 1
print("-" * 50)



# ======================================================
print("\n===========================")
print(" 5. FUNCTIONS")
print("===========================")

def multiply(a, b):
    return a * b

print("Multiplication:", multiply(6, 4))
print("-" * 50)

# Exercise:
# Write a function that returns the square of a number.

# ANSWER:
def square(n):
    return n * n

print("Exercise Answer → square(5):", square(5))
print("-" * 50)



# ======================================================
print("\n===========================")
print(" 6. LISTS")
print("===========================")

animals = ["cat", "dog", "rabbit"]
print("Animal list:", animals)

for a in animals:
    print("Animal:", a)
print("-" * 50)

# Exercise:
# Add "horse" to the list and print the updated list.

# ANSWER:
animals.append("horse")
print("Exercise Answer → Updated list:", animals)
print("-" * 50)



# ======================================================
print("\n===========================")
print(" 7. DICTIONARIES")
print("===========================")

book = {
    "title": "Python Basics",
    "author": "John Doe",
    "pages": 150
}
print("Book dictionary:", book)
print("Book title:", book["title"])
print("-" * 50)

# Exercise:
# Create dictionary → person: name, age, city.
# Print only the city.

# ANSWER:
person = {
    "name": "Tani",
    "age": 20,
    "city": "Karachi"
}
print("Exercise Answer → City:", person["city"])
print("-" * 50)



# ======================================================
print("\n===========================")
print(" 8. TUPLES & SETS")
print("===========================")

my_tuple = ("rose", "tulip", "sunflower")
print("Tuple:", my_tuple)

my_set = {"red", "green", "blue", "red"}
print("Set (no duplicates):", my_set)
print("-" * 50)

# Exercise:
# Create a set of 3 numbers and print it.

# ANSWER:
number_set = {1, 2, 3}
print("Exercise Answer → Set:", number_set)
print("-" * 50)



# ======================================================
print("\n===========================")
print(" 9. CLASSES (OOP)")
print("===========================")

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def info(self):
        return f"Student: {self.name}, Roll No: {self.roll}"

s = Student("Tani", 101)
print(s.info())
print("-" * 50)

# Exercise:
# Make a class Car with brand & year.
# Create an object and print brand.

# ANSWER:
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

car1 = Car("Toyota", 2020)
print("Exercise Answer → Car brand:", car1.brand)
print("-" * 50)



# ======================================================
print("\n===========================")
print("10. FILE HANDLING")
print("===========================")

content = "Hello! This text was written by Python."

with open("example.txt", "w") as file:
    file.write(content)

print("File 'example.txt' created!")
print("-" * 50)

# Exercise:
# Write your name into a new file name.txt

# ANSWER:
with open("name.txt", "w") as f:
    f.write("Tani")
print("Exercise Answer → File 'name.txt' created!")
print("-" * 50)



print("\n🎉 Completed! Keep practicing! 🎉")
