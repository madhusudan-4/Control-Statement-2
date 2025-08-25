'''  5. Write a program to find the sum of all Natural numbers from 1 to N, where you have to take N as input from user.
Input:- N = 10 
Output:- 55  '''

N = int(input("Enter a positive integer: "))

if N > 0:
    total = 0
    for i in range(1, N + 1):
        total += i
    print("Sum =", total)
else:
    print("Please enter a positive integer.")

