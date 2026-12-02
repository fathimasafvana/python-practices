#  question: Check if two strings are anagrams.

# Inp : s1 = "Silent", s2 = "Listen"
# Out: True

# Inp : s1 = "Hey", s2 = "Hi"
# Out: False

# Check if two strings are anagrams

a = input("Enter first string: ").lower()
b = input("Enter second string: ").lower()

first = {}
second = {}

for i in a:
    if i in first:
        first[i] += 1
    else:
        first[i] = 1

for j in b:
    if j in second:
        second[j] += 1
    else:
        second[j] = 1

if first == second:
    print(True)
else:
    print(False)