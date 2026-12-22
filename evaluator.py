from exceptions import CalculationError, MathDomainError


class Evaluator:
    def __init__(self, operator_registry):
        self.operator_registry = operator_registry

    def evaluate(self, expression):

        node_type = expression[0]

        try:
            if node_type == "number":
                return expression[1]

            if node_type == "sign":
                return -self.evaluate(expression[1])

            if node_type == "unary":
                operator = self.operator_registry.get(expression[1])
                operand = self.evaluate(expression[2])

                result = operator.apply(operand)

                return self.validate_result(result)

            if node_type == "binary":
                operator = self.operator_registry.get(expression[1])

                left = self.evaluate(expression[2])
                right = self.evaluate(expression[3])

                result = operator.apply(left, right)

                return self.validate_result(result)

            raise CalculationError("Unknown expression type")

        except (ValueError, ZeroDivisionError, OverflowError) as error:
            raise CalculationError(str(error)) from error

    @staticmethod
    def validate_result(self, result):
        if isinstance(result, complex):
            raise MathDomainError("The result is not a real number")

        return result
