# Question: Check if an array has two elements whose sum is even.
arr = [5,7]
# out: True 
# explanation : 5+7 is even

even_count =0
odd_count =0
for num in arr:
    if num % 2 == 0:
        even_count +=1
    else:
        odd_count = 1
if even_count >=2 or odd_count >=2:
    print(True)
else:
    print(False)


    
    
