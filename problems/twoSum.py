class Solution(object):
    def twoSum(self, num, target):
        mp = {}  # Dictionary to store element -> index
        for i, num in enumerate(num):
            complement = target - num
            # If complement found, return indices
            if complement in mp:
                return [mp[complement], i]
            # Store current element and index
            mp[num] = i
        # No pair found
        return [-1, -1]

solution = Solution()
arr = list(map(int, input().split()))
target = int(input())
print(solution.twoSum(arr, target))