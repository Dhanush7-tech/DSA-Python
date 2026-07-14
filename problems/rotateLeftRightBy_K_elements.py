def reverse(arr,index1,index2):
    arr[index1:index2+1] = reversed(arr[index1:index2+1])
def solution(arr,index,direction):
    n = len(arr)
    if n == 0 or index == 0:
        return arr
    index = index % n
    if direction == "L":
        reverse(arr,0,n-1)
        reverse(arr,0,n-index-1)
        reverse(arr,n-index,n-1)
    elif direction == "R":
        reverse(arr,0,n-1)
        reverse(arr,0,index-1)
        reverse(arr,index,n-1)
    return arr
arr = list(map(int, input("Enter the array: ").split()))
index = int(input("Enter the index: "))
direction = input("Enter the direction (L/R): ")
print(solution(arr,index,direction))
