# Helper Funcation
def getValidNumber(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("❌ please enter a valid number.")


def getValidIntNumber(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("❌ please enter a valid Integer number.")
