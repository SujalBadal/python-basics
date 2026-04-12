#Problem: Create a recursive function to calculate the factorial of a number.
#we need to find end case only where it will stop
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)