from abc import ABC, abstractmethod


class Operator(ABC):
    def __init__(self, symbol, precedence):
        self.symbol = symbol
        self.precedence = precedence
