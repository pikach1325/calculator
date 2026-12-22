from binary_operator import BinaryOperator


class Addition(BinaryOperator):
    def __init__(self):
        super().__init__("+", 1) # initialize the "basic" operator class

    def apply(self, left, right):
        return left + right


class Subtraction(BinaryOperator):
    def __init__(self):
        super().__init__("-", 1)

    def apply(self, left, right):
        return left - right


class Multiplication(BinaryOperator):
    def __init__(self):
        super().__init__("*", 2)

    def apply(self, left, right):
        return left * right

