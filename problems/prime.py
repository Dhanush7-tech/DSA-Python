def solution(n):
    count = 0
    if n == 2:
        return "Prime number"
    elif n < 2:
        return "Not a prime number"
    elif n > 2:
        for i in range(1, n + 1):
            if n % i == 0:
                count += 1
    if count == 2:
        return "Prime number"
    else:
        return "Not a prime number"
n = int(input("Enter the number: "))
print(solution(n))