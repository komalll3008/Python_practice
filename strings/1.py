# Q1. Write a program to count vowels and consonants in a string.

s = input("Enter a string: ")

vowels = 0
consonants = 0

# Traverse each character in the string
for ch in s:

    # Check whether character is an alphabet
    if ch.isalpha():

        # Check whether character is a vowel
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

# Display the results
print("Vowels:", vowels)
print("Consonants:", consonants)