# Maximum of two numbers
# run program using command : python3 -m Basic_Python_Programs.maximum-of-two-numbers
from utils.helper import getValidNumber


def maximumOfTwoNumber(n1, n2):
    return n1 if n1 > n2 else n2


num1 = getValidNumber("Enter First Number : ")
num2 = getValidNumber("Enter Secound Number : ")

maxNumber = maximumOfTwoNumber(num1, num2)

print(f"{maxNumber:.2f} is Maximum Number...")
