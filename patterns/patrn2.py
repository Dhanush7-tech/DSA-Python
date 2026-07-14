def solution(n):
    for i in range(n+1):
        for j in range(i):
            print("*",end = " ")
        print()    
n = int(input("Enter the number of rows: "))
solution(n)        