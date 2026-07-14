def solution(arr):
    n = len(arr)
    target = n // 2
    hash = {}
    for i in range(n):
        hash[arr[i]] = hash.get(arr[i],0) + 1
    for key in hash:
        if hash[key] > target:
            return key
arr = list(map(int, input().split()))
print(solution(arr))