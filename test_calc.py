import pytest
from calculator import Calculator
from exceptions import CalculatorError


@pytest.fixture
def calculator():
    return Calculator()


# Simple tests
@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2+3", 5),
        ("8-3", 5),
        ("4*5", 20),
        ("20/4", 5),
        ("2^3", 8),
        ("10%3", 1),
        ("7$4", 7),
        ("3&8", 3),
        ("4@8", 6),
        ("~5", -5),
        ("5!", 120),
        ("123#", 6),
        ("2.3#", 5),
        ("0#", 0),
        ("(2+3)", 5),
        ("  2 + 3  ", 5),
    ],
)
def test_simple_expressions(calculator, expression, expected):
    assert calculator.calculate(expression) == expected


# Complex tests - at least 20 required
@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2+3*4", 14),
        ("(2+3)*4", 20),
        ("20/5/2", 2),
        ("20-5-3", 12),
        ("2^3^2", 64),
        ("2^3%3", 2),
        ("2+3$5", 7),
        ("10&3+2", 5),
        ("2+3@9", 8),
        ("2*3@9", 7.5),
        ("2*(3+4)^2", 98),
        ("((2+3)*4)-5", 15),
        ("(10%4)*2", 4),
        ("(2+3)*(4+5)", 45),
        ("-5+8", 3),
        ("(-3)^2", 9),
        ("2^-3", 0.125),
        ("3!!", 720),
        ("5!#", 3),
        ("99##", 9),
    ],
)
def test_complex_expressions(calculator, expression, expected):
    assert calculator.calculate(expression) == pytest.approx(expected)


# Invalid input tests
@pytest.mark.parametrize(
    "expression",
    [
        "",
        "2+",
        "*3",
        "(2+3",
        "2 3",
        "2+3a",
    ],
)
def test_invalid_expressions(calculator, expression):
    with pytest.raises(CalculatorError):
        calculator.calculate(expression)


# Mathematical error tests
@pytest.mark.parametrize(
    "expression",
    [
        "10/0",
        "10%0",
        "(-3)!",
        "3.5!",
        "0^0"
    ],
)
def test_mathematical_errors(calculator, expression):
    with pytest.raises(CalculatorError):
        calculator.calculate(expression)


# Digit sum operator edge cases
@pytest.mark.parametrize(
    "expression, expected",
    [
        ("123#", 6),
        ("99##", 9),
        ("2.3#", 5),
        ("123#-", -6),
        ("5!#", 3),
        ("(12+3)#", 6),
    ],
)
def test_digit_sum_edge_cases(calculator, expression, expected):
    assert calculator.calculate(expression) == expected
