
arr = [5, 3, 4, 1, 2]

for i in range(1, len(arr)):
    key = arr[i]

    for j in range(i - 1, -1, -1):
        if arr[j] > key:
            arr[j + 1] = arr[j]
            arr[j] = key
        else:
            break

print(arr)