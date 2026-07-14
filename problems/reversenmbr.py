def solution(n):
    word = str(n)
    arr = []
    for i in word:
        arr.append(i)
    arr = arr[::-1]
    for i in arr:
        print(i,end="")
n = int(input("Enter the number: "))
solution(n)