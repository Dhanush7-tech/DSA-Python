def largest(arr):
    return max(arr)
arr = list(map(int,input("Enter the array:").split()))
print("Largest element is:",largest(arr))

# Function to find the largest element in the array
def findLargestElement(arr, n):
    max = arr[0]  # Initialize max with the first element in the array

    # Iterate through the array to find the maximum element
    for i in range(1, n):
        if arr[i] > max:  # If the current element is greater than max, update max
            max = arr[i]

    return max  # Return the largest element found