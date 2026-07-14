def solution(arr):
    if len(arr) == 0:
        return []
    elif len(arr) == 1:
        return arr
    elif len(arr) == 2:
        return [arr[1], arr[0]]
    temp = arr[0]
    for i in range(len(arr)-1):
        arr[i] = arr[i+1]
    arr[len(arr)-1] = temp
    return arr
arr = list(map(int, input("Enter the array: ").split()))
print(solution(arr))