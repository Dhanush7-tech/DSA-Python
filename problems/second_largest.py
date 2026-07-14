def solution(arr,n):
    if n == 0 or n ==1:
        print("-1","-1")
    small = min(arr)
    large = max(arr)
    arr.sort()
    second_small = large
    second_large = small
    for i in range(n,0,-1):
        if arr[i-1] <  large and arr[i-1] != small:
            second_small = arr[i-1]
    for i in range(n):
        if arr[i] > small and arr[i] != large:
            second_large = arr[i]
    print(second_small, second_large)
arr = list(map(int, input("Enter the array: ").split()))
n = len(arr)
solution(arr,n)