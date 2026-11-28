# Import required modules
import random
import string

# Accept password length
length = int(input("Enter Password Length: "))

# Create character collections
letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

# Combine all characters
characters = letters + digits + symbols

# Initialize empty password
password = ""

# Generate random password
for i in range(length):
    password += random.choice(characters)

# Display generated password
print("Generated Password:", password)