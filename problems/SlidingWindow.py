def solution(arr,k):
    n = len(arr)
    left = 0
    max_len = 0
    cur_sum = 0
    for right in range(n):
        cur_sum += arr[right]
        while cur_sum > k:
            cur_sum -= arr[left]
            left += 1
        if cur_sum == k:
            max_len = max(max_len,right -left + 1)
    return max_len
arr = list(map(int, input("Enter the array: ").split()))
k = int(input("Enter the target: "))
print(solution(arr,k))        
    