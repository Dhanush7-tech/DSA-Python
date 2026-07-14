def is_Sorted(arr):
    sorted_arr = sorted(arr)
    if sorted_arr == arr:
        return "Yes"
    else:        return "No"
arr = list(map(int, input("Enter the array: ").split()))
print(is_Sorted(arr))