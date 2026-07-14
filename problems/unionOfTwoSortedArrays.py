class solution:
    def findUnion(self,arr1,arr2):
        n = len(arr1)
        m = len(arr2)
        set1 = set(arr1) | set(arr2)
        return sorted(list(set1))
    def findUnion2(self,arr1,arr2):
        n = len(arr1)
        m = len(arr2)
        i = j = 0
        union = []
        while i < n and j < m:
            if arr1[i] < arr2[j]:
                if not union or union[-1] != arr1[i]:
                    union.append(arr1[i])
                i += 1
            elif arr1[i] > arr2[j]:
                if not union or union[-1] != arr2[j]:
                    union.append(arr2[j])
                j += 1
            else:
                if not union or union[-1] != arr1[i]:
                    union.append(arr1[i])
                i += 1
                j += 1
        while i < n:
            if not union or union[-1] != arr1[i]:
                union.append(arr1[i])
            i += 1
        while j < m:
            if not union or union[-1] != arr2[j]:
                union.append(arr2[j])
            j += 1
        return union
    
arr1 = list(map(int, input("Enter the first sorted array: ").split()))
arr2 = list(map(int, input("Enter the second sorted array: ").split()))
obj = solution()
#result = obj.findUnion(arr1,arr2)
result2 = obj.findUnion2(arr1,arr2)
#print(result)
print(result2)
