num = 1223342
digit = 2
count = 0

while num > 0:
    rem = num % 10

    if rem == digit:
        count += 1

    num = num // 10

print("Frequency:", count)