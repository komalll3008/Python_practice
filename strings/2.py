# Q2. Write a program to reverse each word without changing word order.

s = input("Enter a sentence: ")

# Separate sentence into individual words
words = s.split()

result = []

# Traverse each word
for word in words:

    # Reverse the current word
    rev = word[::-1]

    # Add reversed word to result list
    result.append(rev)

# Join all reversed words with spaces
print("Result:", " ".join(result))