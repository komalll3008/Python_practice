# Import random module
import random

# Generate a random integer
print("Random Number:", random.randint(1, 100))

# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

# Select a random element
print("Random Choice:", random.choice(numbers))

# Shuffle the list randomly
random.shuffle(numbers)
print("Shuffled List:", numbers)

# Generate a random floating-point number
print("Random Float:", random.random())

# Generate a random number within a range
print("Random Number:", random.randrange(1, 50))