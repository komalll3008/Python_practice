# Q5. Write a program to remove duplicate characters from a string.

s = input("Enter a string: ")

# Create an empty string
result = ""

# Traverse each character
for ch in s:

    # Check if character is not already present
    if ch not in result:

        # Add character to result
        result += ch

# Display string without duplicates
print("After removing duplicates:", result)