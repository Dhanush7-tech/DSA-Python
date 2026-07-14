def solution(arr):
    n = len(arr)
    set1 = set(arr)
    list1 = list(set1)
    m = len(list1)
    total_spaces = n-m
    for i in range(total_spaces):
        list1.append(" ")
    print(list1)
arr = list(map(int, input("Enter the array: ").split()))
solution(arr)