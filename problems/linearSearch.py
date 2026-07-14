def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i] ==  target:
            return i
    else:
        return -1
arr = list(map(int, input("Enter the array: ").split()))
target = int(input("Enter the target: "))
print(linear_search(arr,target))