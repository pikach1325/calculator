from exceptions import ParserError


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current(self):
        if self.position >= len(self.tokens):
            return None

        return self.tokens[self.position]

    def _match_symbol(self, symbol):
        token = self.current()

        if token is not None:
            if token == ("SYMBOL", symbol):
                self.position += 1
                return True

        return False

    def parse(self):
        if not self.tokens:
            raise ParserError("Expression cannot be empty")

        result = self.parse_add_sub(True)

        if (
            self.current() is not None
        ):  # current should be equal to None at the end, if not - found irecognizeable token
            raise ParserError(f"Unexpected token: {self.current()[1]}")

        return result

    # ------- precedence 1 -------
    def parse_add_sub(self, is_start):
        if is_start and self.current() == ("SYMBOL", "+"):
            raise ParserError("No such thing as unary '+'")

        left = self.parse_mul_div(is_start)

        while self.current() is not None:
            token = self.current()

            if token[0] == "SYMBOL" and token[1] in ("+", "-"):
                operator = token[1]
                self.position += 1

                right = self.parse_mul_div(
                    False
                )  # continuing the parsing from the right side of the expression _ + _

                left = ("binary", operator, left, right)
            else:
                break

        return left

    # ------- precedence 2 -------
    def parse_mul_div(self, is_start):
        left = self.parse_power(is_start)

        while self.current() is not None:
            token = self.current()

            if token[0] == "SYMBOL" and token[1] in ("*", "/"):
                operator = token[1]
                self.position += 1

                right = self.parse_power(False)

                left = ("binary", operator, left, right)
            else:
                break

        return left

    # ------- precedence 3 -------
    def parse_power(self, is_start):
        initial_minuses = 0

        if is_start:  # checking for unary minus/es
            while self._match_symbol("-"):
                initial_minuses += 1

            if initial_minuses > 0:
                token = self.current()

                if token is not None:
                    if token == ("SYMBOL", "~") or token == ("SYMBOL", "!"):
                        raise ParserError(
                            "Unary minus must be followed by a number, parentheses or another unary minus"
                        )

        left = self.parse_modulo(is_start)

        while self._match_symbol("^"):  # handles pow
            right = self.parse_modulo(is_start)

            left = ("binary", "^", left, right)

        if initial_minuses % 2 == 1:  # handles unary minus
            left = ("sign", left)

        return left

    # ------- precedence 4 -------
    def parse_modulo(self, is_start):
        left = self.parse_min_max_avg(is_start)

        while self._match_symbol("%"):
            right = self.parse_min_max_avg(False)

            left = ("binary", "%", left, right)

        return left

    # ------- precedence 5 -------
    def parse_min_max_avg(self, is_start):
        left = self.parse_unary(is_start)

        while self.current() is not None:
            token = self.current()

            if token[0] == "SYMBOL" and token[1] in ("$", "&", "@"):
                operator = token[1]
                self.position += 1

                right = self.parse_unary(is_start)

                left = ("binary", operator, left, right)
            else:
                break

        return left

    # ------- precedence 6 -------
    def parse_unary(self, is_start):
        tilde_found = False

        if self._match_symbol("~"):
            tilde_found = True

            if self.current() == ("SYMBOL", "~"):
                raise ParserError("Two following tilde operators are invalid")

        minus_count = 0

        while self._match_symbol("-"):
            minus_count += 1

        if self.current() == (
            "SYMBOL",
            "~",
        ):  # sign minus can not be followed by another tilde
            raise ParserError("Sign minus cannot be followed by tilde")

        if tilde_found:
            token = self.current()

            if token is None or token[0] != "NUMBER":
                raise ParserError("Tilde must be followed by a number")

        result = self.parse_primary(is_start)

        # left to right
        if minus_count % 2 == 1:
            result = ("sign", result)

        if tilde_found:
            result = ("unary", "~", result)

        while self.current() is not None and self.current()[1] in ("!", "#"):
            operator = self.current()[1]
            self.position += 1
            result = ("unary", operator, result)

        return result

    # ------- parenthesis -------
    def parse_primary(self, is_start):
        token = self.current()

        if token is None:
            raise ParserError("Expected an operand (after '~' and or '-')")  # fix later

        if token[0] == "NUMBER":
            self.position += 1
            return "number", token[1]

        if self._match_symbol("("):
            result = self.parse_add_sub(
                True
            )  # run again for expression inside the parenthesis

            if not self._match_symbol(")"):
                raise ParserError("Missing closing parenthesis")

            return result

        raise ParserError(f"Expected a number or parentheses, got '{token[1]}'")
