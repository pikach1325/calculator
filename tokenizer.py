import re

from exceptions import TokenizerError

from typing import ClassVar


class Tokenizer:
    NUMBER_PATTERN = re.compile(r"\d+(?:\.\d*)?|\.\d+")
    VALID_SYMBOLS: ClassVar[set] = {  # linter make problems otherwise..
        "+",
        "-",
        "*",
        "/",
        "^",
        "%",
        "$",
        "&",
        "@",
        "~",
        "!",
        "#",
        "(",
        ")",
    }

    def tokenize(self, expression):
        tokens = []
        position = 0

        while position < len(expression):
            character = expression[position]

            if character.isspace():
                position += 1
                continue

            number_match = self.NUMBER_PATTERN.match(
                expression, position
            )  # returns a number if found one, otherwise none

            if number_match:
                number = float(number_match.group())

                tokens.append(("NUMBER", number))
                position = number_match.end()
                continue

            if character in self.VALID_SYMBOLS:
                tokens.append(("SYMBOL", character))
                position += 1
                continue

            raise TokenizerError(
                f"Invalid character '{character}' at position {position}"
            )  # not a valid character

        return tokens
