def solution(n):
    for i in range(n+1,1,-1):
        for j in range(i+1,1,-1):
            print("*",end = " ")
        print()    
n = int(input("Enter the number of rows: "))
solution(n)        