def solution(n):
    if n == 1:
        return 1
    return n * solution(n-1)
n = int(input("Enter the number: "))
print(solution(n))