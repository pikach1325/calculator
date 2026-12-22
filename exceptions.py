class CalculatorError(Exception):
    """Base exception for all calculator-related errors"""


class TokenizerError(CalculatorError):
    """Raised when the tokenizer encounters an invalid character"""


class ParserError(CalculatorError):
    """Raised when the parser encounters a syntax error or invalid expression structure"""


class RegistryError(CalculatorError):
    """Raised when an operator cannot be found or registered"""


class CalculationError(CalculatorError):
    """Raised when an error occurs during expression evaluation"""


class MathDomainError(CalculationError):
    """Raised for invalid mathematical domains (negative/non-integer factorial, complex result)"""


class DivisionByZeroError(MathDomainError):
    """Raised when attempting to divide or take modulo by zero"""


class NegativeFactorialError(MathDomainError):
    """Raised when attempting to factorial on a negative number"""


class NotIntegerFactorialError(MathDomainError):
    """Raised when attempting to factorial on not an integer"""


class NegativeDigitSumError(MathDomainError):
    """Raised when attempting to digit sum on a negative number"""


class ComplexResultError(MathDomainError):
    """Raised when a result returned a complex number"""

