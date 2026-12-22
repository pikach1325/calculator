from calculator import Calculator
from exceptions import CalculatorError


def main():
    calculator = Calculator()

    print(
            """Welcome to the SOLID Calculator!""",
            """Enter an expression to calculate.""",
            """Type 'exit' to quit.\n"""
          )

    while True:
        expression = input(">>> ").strip()

        if expression.lower() == "exit":
            print("Goodbye!")
            break

        if not expression:
            continue

        try:
            result = calculator.calculate(expression)
            print(f"= {result}")

        except CalculatorError as error:
            print(f"Error: {error}")

        except (ValueError, TypeError, OverflowError) as error:
            print(f"Error: Invalid calculation ({error})")


if __name__ == "__main__":
    main()
