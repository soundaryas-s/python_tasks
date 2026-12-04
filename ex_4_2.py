# 1. Create a dictionary with 5 students and their marks
marks = {"Alice": 85, "Bob": 92, "Charlie": 92, "David": 90, "Eva": 88}
# 2. Create variables to store the highest marks and topper name
topper =  next(iter(marks))
highest = marks[topper]
# 3. Loop through the dictionary
for name, mark in marks.items():
# 4. Check whether the current student's marks are greater than the highest marks
    if mark > highest:
# 5. If yes, update the highest marks and topper name
        highest = mark
        topper = name
# 6. Print the topper's name and marks
print(f"Highest mark: {highest}")
print(f"Topper: {topper}")
# 7. Create a variable to store the total marks
total = 0
# 8. Loop through the dictionary values
for mark in marks.values():
# 9. Add each student's marks to the total
    total += mark
# 10. Calculate the average
average = total / len(marks)
# 11. Print the average
print(f"Average :{average}")


#version 2
topper = max(marks, key = marks.get)
print(f"v2 Topper: {topper}")
print(f"v2 Mark of topper: {marks[topper]}")
average = sum(marks.values()) / len(marks)
print(f"v2 Average mark: {average}")