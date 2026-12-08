a =[10,20,30,40,50,60,70]

target =50
low=0
high = len(a)-1



while low <= high:
    mid = (low + high) //2

    if a[mid] == target :
        print("Index:",mid)
        break
    
    elif a[mid] < target :
        low = mid +1
    else:
        high = mid -1
