# Q4. Write a program to count the frequency of each character.

s = input("Enter a string: ")

# Create an empty dictionary
freq = {}

# Traverse each character
for ch in s:

    # Check if character already exists
    if ch in freq:

        # Increase its count by 1
        freq[ch] += 1

    else:

        # Insert character with initial count 1
        freq[ch] = 1

# Display character frequency
for key, value in freq.items():
    print(key, ":", value)