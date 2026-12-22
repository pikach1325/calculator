from binary_operator import BinaryOperator
from unary_operator import UnaryOperator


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


class Division(BinaryOperator):
    def __init__(self):
        super().__init__("/", 2)

    def apply(self, left, right):
        if right == 0:
            raise ZeroDivisionError("Cannot divide by zero")  # change later for own costumized exception(?)
        return left / right


class Power(BinaryOperator):
    def __init__(self):
        super().__init__("^", 3)

    def apply(self, left, right):
        return pow(left, right)


class Modulo(BinaryOperator):
    def __init__(self):
        super().__init__("%", 4)

    def apply(self, left, right):
        if right == 0:
            raise ZeroDivisionError("Cannot modulo by zero")  # same as in division

        return left % right


class Maximum(BinaryOperator):
    def __init__(self):
        super().__init__("$", 5)

    def apply(self, left, right):
        return left if left > right else right


class Minimum(BinaryOperator):
    def __init__(self):
        super().__init__("&", 5)

    def apply(self, left, right):
        return left if left < right else right


class Average(BinaryOperator):
    def __init__(self):
        super().__init__("@", 5)

    def apply(self, left, right):
        return (left + right) / 2


class Negation(UnaryOperator):
    def __init__(self):
        super().__init__("~", 6)

    def apply(self, operand):
        return -operand


class Factorial(UnaryOperator):
    def __init__(self):
        super().__init__("!", 6)

    def apply(self, operand):
        result = 1

        if operand != int(operand):
            raise ValueError("Factorial accepts integers only")
        if operand < 0:
            raise ValueError("Factorial can not be done on a negative integer")

        for number in range(2, int(operand) + 1):
            result *= number

        return result
