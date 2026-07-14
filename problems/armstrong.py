def solution(n):
    
    string = str(n)
    digits = len(string)
    sum = 0
    for i in string:
        sum += int(i)**digits
    if sum == n:
        return "Armstrong number"
    else:
        return "Not an armstrong number"
n = int(input("Enter the number: "))
print(solution(n))
        