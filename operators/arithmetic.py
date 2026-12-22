from operators.binary_operator import BinaryOperator
from operators.unary_operator import UnaryOperator

from exceptions import (
    DivisionByZeroError,
    NegativeDigitSumError,
    NegativeFactorialError,
    NotIntegerFactorialError,
)


class Addition(BinaryOperator):
    def __init__(self):
        super().__init__("+", 1)  # initialize the "basic" operator class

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
            raise DivisionByZeroError("Cannot divide by zero")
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
            raise DivisionByZeroError("Cannot modulo by zero")

        return left % right


class Maximum(BinaryOperator):
    def __init__(self):
        super().__init__("$", 5)

    def apply(self, left, right):
        return max(right, left)


class Minimum(BinaryOperator):
    def __init__(self):
        super().__init__("&", 5)

    def apply(self, left, right):
        return min(right, left)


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
            raise NotIntegerFactorialError("Factorial accepts integers only")
        if operand < 0:
            raise NegativeFactorialError(
                "Factorial can not be done on a negative integer"
            )

        for number in range(2, int(operand) + 1):
            result *= number

        return result


class DigitSum(UnaryOperator):
    def __init__(self):
        super().__init__("#", 6)

    def apply(self, operand):
        if operand < 0:
            raise NegativeDigitSumError("Digit sum only works on positive numbers")

        digits = str(operand).replace(".", "")
        result = 0

        for digit in digits:
            result += int(digit)

        return result
