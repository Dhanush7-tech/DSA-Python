class solution:
    def count(self,arr):
     for i in range(len(arr)):
        if arr.count(arr[i]) == 1:
            return arr[i]  #n^2
    def hash(self,arr):
        hash = {}
        for i in range(len(arr)):
            hash[arr[i]] = hash.get(arr[i],0) + 1
        for key in hash:
            if hash[key] == 1:
                return key  #2n
    
            
        
arr = list(map(int, input("Enter the array: ").split()))
obj = solution()
result = obj.count(arr)
result1 = obj.hash(arr)
print(result)
print(result1)