def solution(arr):
    n = len(arr)
    min_price = arr[0]
    max_price = 0
    for i in range(n):
        min_price = min(min_price,arr[i])
        max_price = max(max_price,arr[i] - min_price)
    return max_price
arr = list(map(int,input().split()))
print(solution(arr))