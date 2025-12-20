# Add two numbers
# run program using command : python3 -m Basic_Python_Programs.add-two-numbers
from utils.helper import getValidNumber

def addTwoNumbers(num1, num2):
    return num1 + num2


num1Input = getValidNumber("Enter first Number : ")
num2Input = getValidNumber("Enter secound Number : ")

total = addTwoNumbers(num1Input, num2Input)
print(f"Sum of {num1Input:.2f} and {num2Input:.2f} is : {total:.2f}")
