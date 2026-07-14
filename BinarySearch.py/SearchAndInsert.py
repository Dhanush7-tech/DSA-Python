def solution(arr,x):
    n = len(arr)
    low,high = 0,n-1
    ans = n
    while low <= high:
        mid = (low+high) // 2
        
        if arr[mid] < x:
            low = mid+1
        elif arr[mid] >= x:
            ans = mid
            high = mid - 1
    return ans
arr = list(map(int,input("Enter the array:").split()))
x = int(input("Enter the target:"))
lower_bound = solution(arr,x)
print(lower_bound)

            