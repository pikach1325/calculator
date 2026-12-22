from abc import abstractmethod

from operators.operator import Operator


class UnaryOperator(Operator):
    @abstractmethod
    def apply(self, operand):
        pass
