def palindrome(n):
    word = str(n)
    if word == word[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")

n = int(input("Enter the number: "))
palindrome(n)
        