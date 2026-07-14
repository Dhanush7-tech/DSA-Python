def solution(n):
    for i in range(2*n):
        if(i<n):
            # Print leading spaces
            for j in range(n - i - 1):
                print(" ", end="")
            # Print stars
            for j in range(2 * i + 1):
                print("*", end="")
            # Print trailing spaces
            for j in range(n - i - 1):
                print(" ", end="")
            # Move to next row
            print()       
    for k in range(n):
                for j in range(k):
                    print(" ", end="")
                for j in range(2*n-(2*k+1)):
                    print("*", end="")
                for j in range(k):
                    print(" ", end="")
                print()
n = int(input("Enter the number of rows: "))
solution(n)