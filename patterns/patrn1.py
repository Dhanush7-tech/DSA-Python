def solution(n):
    for i in range(n):
        for j in range(n):
            print("*",end = " ")
        print()    
n = int(input("Enter the number of rows: "))
solution(n)        