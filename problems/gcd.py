def solution(a,b):
    mnmn = min(a,b)
    for i in range(mnmn,0,-1):
        if a % i == 0 and b % i == 0:
            return i
    return 1
gcd = solution(12,15)
print(gcd)