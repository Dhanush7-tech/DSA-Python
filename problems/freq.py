def freq_count(arr):
    s = set(arr)
    list1 = list(s)
    freq = []
    for i in range(len(list1)):
        freq.append(arr.count(list1[i]))
    dict = {k:v for k,v in zip(list1, freq)}
    print(dict)
arr = list(map(int, input("Enter the array: ").split()))
freq_count(arr)