# Question 1: Check if a string is Palindrome.

str = input("Enter a string:")
reverse =""

for char in str: 
    reverse = char + reverse
if str == reverse:
    print("palindrom")
else:
    print("Not palindrom")
