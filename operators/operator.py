from abc import ABC


class Operator(ABC):
    def __init__(self, symbol, precedence):
        self.symbol = symbol
        self.precedence = precedence
