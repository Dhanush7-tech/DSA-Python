def pattern7(n):
        # Outer loop for rows
        for i in range(n):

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
n = int(input("Enter the number of rows: "))
pattern7(n)