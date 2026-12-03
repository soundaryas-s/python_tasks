numbers = [41, 12, 13, 11, 90]
if not numbers:
    print("The list is empty.")
else:
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    print("The largest number is:", largest)
    smallest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num
    print("The smallest number is:", smallest)
    total = 0
    for num in numbers:
        total = total + num
    average = total / len(numbers)
    print("The average is:", average)

    # built-in functions
    largest = max(numbers)
    print(largest)

    smallest = min(numbers)
    print(smallest)

    total = sum(numbers)
    print(total)

    average = total / len(numbers)
    print(average)