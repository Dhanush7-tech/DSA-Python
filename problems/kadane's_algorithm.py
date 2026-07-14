def maxSubArray(arr):

    curr_sum = 0
    max_sum = arr[0]

    for num in arr:

        curr_sum += num

        max_sum = max(max_sum, curr_sum)

        if curr_sum < 0:
            curr_sum = 0

    return max_sum
def maxSubArray(arr):

    max_sum = arr[0] #stores the maximum sum found so far, initialized to the first element of the array
    curr_sum = 0 #stores the sum of the current subarray being considered, initialized to 0

    start = 0 #stores the starting index of the maximum subarray
    
    end = 0 #stores the ending index of the maximum subarray
    
    temp_start = 0 #stores the starting index of the current subarray being considered

    for i in range(len(arr)):

        if curr_sum <= 0:
            curr_sum = arr[i] #start a new subarray from the current element
            
            temp_start = i #update the temporary starting index to the current index
        else:
            curr_sum += arr[i] #extend the current subarray by adding the current element

        if curr_sum > max_sum: #update the maximum sum and the corresponding indices if a new maximum is found
            
            max_sum = curr_sum #update the maximum sum
            
            start = temp_start #update the starting index to the temporary starting index
            
            end = i #update the ending index to the current index

    return max_sum, arr[start:end+1] 