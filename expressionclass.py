class Expression:
    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3

    def display_result(self):
        print(f"The first number is {self.num1}")
        print(f"The second number is {self.num2}")
        print(f"The third number is {self.num3}")

    def add(self):
        result = self.num1 + self.num2 + self.num3
        print(f"The answer is {result}")

exp = Expression(23, 34, 54)
exp.add()

exp2 = Expression(10, 20, 30)
exp2.add()

exp3 = Expression("Spoke", "is", "here")
exp3.add()