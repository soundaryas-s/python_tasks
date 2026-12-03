# 1. read a string from the user
get_input = input("Enter a string: ")
# 2. convert it to lowercase
get_input = get_input.lower()
get_input = get_input.replace(" ", "")  # remove spaces for palindrome check
# 3. compare it with its reverse
#version 1
is_palindrome = True

for i in range(len(get_input) // 2):
    if get_input[i] != get_input[len(get_input) - 1 - i]:
        is_palindrome = False
        break

if is_palindrome:
    print("It is a palindrome")
else:
    print("It is not a palindrome")

#version 2
reverse = get_input[::-1]
# 4. print whether it is a palindrome
if get_input == reverse:
    print("v2 It is a palindrome.")
else:
    print("v2 It is not a palindrome.")