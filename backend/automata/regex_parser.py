CONCAT = "·"
EPSILON = "ε"
EMPTY = "∅"

PRECEDENCE = {
    "|": 1,
    CONCAT: 2,
    "*": 3
}


def is_literal(token):
    return (
        token.isascii() and token.isalnum()
    ) or token in {EPSILON, EMPTY}


def add_concatenation(regex):
    result = []

    for i, current in enumerate(regex):

        result.append(current)

        if i == len(regex) - 1:
            continue

        following = regex[i + 1]

        can_end = (
            is_literal(current)
            or current in {")", "*"}
        )

        can_start = (
            is_literal(following)
            or following == "("
        )

        if can_end and can_start:
            result.append(CONCAT)

    return "".join(result)

def to_postfix(regex):
    regex = "".join(regex.split())

    if not regex:
        raise ValueError("Empty regular expression")

    regex = add_concatenation(regex)

    output = []
    operators = []

    expect_operand = True

    for token in regex:

        if is_literal(token):

            if not expect_operand:
                raise ValueError("Unexpected operand")

            output.append(token)
            expect_operand = False

        elif token == "(":

            if not expect_operand:
                raise ValueError("Unexpected parenthesis")

            operators.append(token)

        elif token == ")":

            if expect_operand:
                raise ValueError("Missing operand")

            while operators and operators[-1] != "(":
                output.append(operators.pop())

            if not operators:
                raise ValueError("Unmatched parenthesis")

            operators.pop()
            expect_operand = False

        elif token == "*":

            if expect_operand:
                raise ValueError("Missing operand before *")

            output.append(token)

        elif token in {"|", CONCAT}:

            if expect_operand:
                raise ValueError("Missing operand")

            while (
                operators
                and operators[-1] != "("
                and PRECEDENCE[operators[-1]]
                    >= PRECEDENCE[token]
            ):
                output.append(operators.pop())

            operators.append(token)
            expect_operand = True

        else:
            raise ValueError(
                f"Invalid character: {token}"
            )

    if expect_operand:
        raise ValueError("Incomplete expression")

    while operators:

        operator = operators.pop()

        if operator == "(":
            raise ValueError("Unmatched parenthesis")

        output.append(operator)

    return "".join(output)