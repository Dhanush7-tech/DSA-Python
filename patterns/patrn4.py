5
def solution(n):
    for i in range(n,0,-1):
        for j in range(1,i+1):
            print(j,end = " ")
        print()    
n = int(input("Enter the number of rows: "))
solution(n) 