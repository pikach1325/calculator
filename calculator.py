from evaluator import Evaluator
from expression_parser import Parser
from operators.operator_registry import create_operator_registry
from tokenizer import Tokenizer


class Calculator:
    def __init__(self):
        self.tokenizer = Tokenizer()
        self.operator_registry = create_operator_registry()
        self.evaluator = Evaluator(self.operator_registry)

    def calculate(self, expression):
        tokens = self.tokenizer.tokenize(expression)

        parser = Parser(tokens)
        parsed_expression = parser.parse()

        return self.evaluator.evaluate(parsed_expression)
