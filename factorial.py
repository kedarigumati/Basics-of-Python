## A number can be said as a strong number if the sum of the factorial of the individual digits is equal to the number itself. For example, 145 is a strong number because 1! + 4! + 5! = 145. Write a Python program to check whether a given number is a strong number or not.
n = int(input("Enter a number: "))
sum_of_factorials = 0
temp = n

while temp > 0:
    digit = temp % 10
    factorial = 1
    for i in range(1, digit + 1):
        factorial *= i
    sum_of_factorials += factorial
    temp //= 10

if sum_of_factorials == n:
    print(n, "is a strong number.")
else:
    print(n, "is not a strong number.")
    