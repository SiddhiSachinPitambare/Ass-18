class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def sub(a, b):
        return a - b

    @staticmethod
    def mul(a, b):
        return a * b

    @staticmethod
    def div(a, b):
        return a / b

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))

print("Addition:", Calculator.add(a, b))
print("Subtraction:", Calculator.sub(a, b))
print("Multiplication:", Calculator.mul(a, b))
print("Division:", Calculator.div(a, b))