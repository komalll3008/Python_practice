# Q3. Write a program to check whether a string is palindrome or not.

s = input("Enter a string: ")

# Convert string into lowercase
s = s.lower()

# Remove spaces from the string
s = s.replace(" ", "")

# Reverse the string
rev = s[::-1]

# Compare original and reversed string
if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")