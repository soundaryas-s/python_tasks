N = int(input("Enter a number:"))
total = 0
if N < 1:
    print("Please enter a positive number")
else:
    for i in range(1,N+1):
        total += i
    print(f"sum of {N} for natural number is {total}")
    print(N*(N+1)//2)