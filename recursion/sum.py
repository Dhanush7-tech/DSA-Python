def solution(n):
    if n == 0:
        return 0
    return n + solution(n-1)

n = int(input("Enter the number: "))
print(solution(n))