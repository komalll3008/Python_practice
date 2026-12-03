arr = [10, 25, 8, 40, 15]

largest = arr[0]
second = None

for num in arr:
    if num > largest:
        second = largest
        largest = num

    elif num != largest:
        if second == None or num > second:
            second = num

print("Second Largest:", second)