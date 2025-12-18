# Add two numbers

# Helper Funcation
def getValidNumber(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("❌ please enter a valid number.")


def addTwoNumbers(num1, num2):
    return num1 + num2

num1Input = getValidNumber("Enter first Number : ")
num2Input = getValidNumber("Enter secound Number : ")

total = addTwoNumbers(num1Input, num2Input)
print(f"Sum of {num1Input:.2f} and {num2Input:.2f} is : {total:.2f}")