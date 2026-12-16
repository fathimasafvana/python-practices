# Question: Find the Most Frequently Occurring Word
# Write a Python program that takes a sentence as input and finds the word that appears the most number of times.

# inp="python is easy and python is powerful and python is popular"

s = input("Enter a sentance:").lower().split()

frequency = {}
max_count =0
for i in s:
    if i in frequency :
        frequency[i] +=1
    else:
        frequency[i] =1

    if frequency [i] > max_count:
        max_count = frequency[i]
        word =i
print(" word:",word)
print("frequency:",max_count)

