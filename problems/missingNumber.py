class solution:
    def sum(self,arr):
        n = len(set(arr)) +1
        sum1 = sum(set(arr))
        exp_sum = n * (n + 1) // 2
        return exp_sum - sum1
    def hash_set(self,arr):
        n = len(arr)+1
        hash_set = set(arr)
        for i in range(1, n):
            if i not in hash_set:
                return i
        return -1
    def hashing(self,arr):
        n = len(arr) + 1
        hash = [0] * (n + 1)
        for i in range(n - 1):
            hash[arr[i]] += 1
        for i in range(1, n + 1):
            if hash[i] == 0:
                return i
        return -1

arr = list(map(int, input("Enter the array: ").split()))
obj = solution()
result = obj.sum(arr)
result1 = obj.hash_set(arr)
result2 = obj.hashing(arr)
print(result)
print(result1)
print(result2)