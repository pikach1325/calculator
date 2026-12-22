from abc import abstractmethod

from operators.operator import Operator


class BinaryOperator(Operator):
    @abstractmethod
    def apply(self, left, right):
        pass
