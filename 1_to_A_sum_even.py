'''  6. You are given an integer A, you need to find and return the sum of all the even numbers 
between 1 and A. Even numbers are those numbers that are divisible by 2. 
Input:- A = 5 
Output:- 6 
Explanation:- Even numbers between [1, 5] are (2, 4).  '''

A = int(input("Enter a positive integer: "))

if A > 0:
    total = 0
    for i in range(2, A + 1, 2): 
        total += i
    print("Sum of even numbers =", total)
else:
    print("Please enter a positive integer.")
