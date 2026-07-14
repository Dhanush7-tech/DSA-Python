def longest_zero_sum(arr):
    n = len(arr)
    prefix_sum = 0
    mp = {}
    max_len = 0
    for i in range(n):
        prefix_sum += arr[i]
        if prefix_sum == 0:
            max_len = i + 1
        elif prefix_sum in mp:
            length = i - mp[prefix_sum]
            max_len = max(max_len, length)
        else:
            mp[prefix_sum] = i
        
    return max_len

arr = list(map(int, input("Enter the array: ").split()))
print(longest_zero_sum(arr))