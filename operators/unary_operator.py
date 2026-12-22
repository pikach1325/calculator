from abc import abstractmethod
from operator import Operator


class UnaryOperator(Operator):
    @abstractmethod
    def apply(self, operand):
        pass
