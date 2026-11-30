mark = int(input("Enter your mark: "))
if not 0 <= mark <=100:
    print("Invalid mark. Please enter a mark between 0 and 100.")
elif mark >= 80:
    print("Your grade is A.")
elif mark >= 60:
    print("Your grade is B.")
elif mark >= 40:
    print("Your grade is C.")
else:
    print("You have failed.")