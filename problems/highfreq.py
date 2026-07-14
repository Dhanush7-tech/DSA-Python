def Frequency(arr):
        freq_map = {}        
        # Count frequencies
        for num in arr:
            freq_map[num] = freq_map.get(num, 0) + 1
        maxFreq = 0
        minFreq = len(arr)
        maxEle = 0
        minEle = 0
        for element, count in freq_map.items():
            if count > maxFreq:
                maxFreq = count
                maxEle = element
            if count < minFreq:
                minFreq = count
                minEle = element
        # Print results
        print("The highest frequency element is:", maxEle)
        print("The lowest frequency element is:", minEle)
# Example usage
arr = list(map(int, input("Enter the array: ").split()))
Frequency(arr)

