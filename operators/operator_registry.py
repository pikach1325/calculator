from operators.arithmetic import *
from exceptions import RegistryError


class OperatorRegistry:
    def __init__(self):
        self._operators = {}

    def register(self, operator):
        if operator.symbol in self._operators:
            return

        self._operators[operator.symbol] = operator

    def get(self, symbol):
        if symbol not in self._operators:
            raise RegistryError(f"Unknown operator: {symbol}")

        return self._operators[symbol]

    def get_all_operators(self):
        return self._operators.values()


def create_operator_registry():
    registry = OperatorRegistry()

    operators = [
        Addition(),
        Subtraction(),
        Multiplication(),
        Division(),
        Power(),
        Modulo(),
        Maximum(),
        Minimum(),
        Average(),
        Negation(),
        Factorial(),
        DigitSum(),
    ]

    for operator in operators:
        registry.register(operator)

    return registry
