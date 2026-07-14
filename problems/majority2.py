def solution(arr):
    n = len(arr)
    mp = {}
    result = []
    for i in range(n):
        mp[arr[i]] = mp.get(arr[i],0) + 1
    for key in mp:
        if mp[key] > n/3 :
            result.append(key)
    return result
arr = list(map(int, input("Enter the array: ").split()))
print(solution(arr))