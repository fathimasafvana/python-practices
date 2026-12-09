
string = input("Enter a string: ")

dic = {}

for char in string:
    if char not in dic:
        dic[char] = 1
    else:
        dic[char] += 1

for char in string:
    if dic[char] == 1:
        print("First non-repeating:", char)
        break
    else:
        print("No repeating char")
