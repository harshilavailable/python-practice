# Factorial of a number
# run program using command : python3 -m Basic_Python_Programs.factorial-of-a-number
from utils.helper import getValidIntNumber


def factorialNumber(n):
    if n <= 1:
        return n
    else:
        return factorialNumber(n - 1) * n


userNumber = getValidIntNumber("Enter Numner : ")

factorialNum = factorialNumber(userNumber)

print(f"Factorial Number of {userNumber} is {factorialNum}.")
