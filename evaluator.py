
# HIT137 Assignment 2 - Question 2
# Mathematical Expression Evaluator


def tokenize(expression):
    """Convert a mathematical expression into a list of tokens."""


    tokens = []
    i = 0

    while i < len(expression):
        char = expression[i]

        # Ignore whitespace
        if char.isspace():
            i += 1
            continue

        # Identify whole numbers and decimal numbers
        if char in "0123456789":
            start = i

            while i < len(expression) and expression[i] in "0123456789":
                i += 1
            #Check for a decimal point
            if i< len(expression) and expression[i] ==".":
                i += 1

                # Ensure a digit follows the decimal point
                if i == len(expression) or expression[i] not in "0123456789":
                    raise ValueError("Invalid decimal number")

                # Collect digits after the decimal point
                while i < len(expression) and expression[i] in "0123456789":
                    i += 1
            

            number = expression[start:i]
            tokens.append(("NUM", number))
            continue

        # Identify mathermatical operators
        if char in "+-*/%^":
            tokens.append(("OP", char))
            i += 1
            continue

        # Identify opening parenthese
        if char == "(":
            tokens.append(("LPAREN", char))
            i += 1
            continue

        # Identify closing parenteses
        if char == ")":
            tokens.append(("RPAREN", char))
            i += 1
            continue
        
        # Identify unsupported characters
        raise ValueError("Invalid character: " + char)

    # Mark the end of the expression
    tokens.append(("END", ""))

    return tokens

# Recursive descent parser

def parse_primary(tokens, i):
    """Parse a number token and return its value and next position."""

    token_type, token_value = tokens[i]

    if token_type == "NUM":
        if "." in token_value:
            number = float(token_value)
        else:
            number = int(token_value)

        return number, i + 1

    raise ValueError("Expected a number")

def parse_expression(tokens, i):
    """Parse addition and subtraction expressions."""

    left, i = parse_term(tokens, i)

    while tokens[i][0] == "OP" and tokens[i][1] in "+-":
        operator = tokens[i][1]
        i += 1

        right, i = parse_term(tokens, i)

        left = (operator, left, right)

    return left, i

def parse_term(tokens, i):
    """Parse multiplication, division and modulo expressions."""

    left, i = parse_primary(tokens, i)

    while tokens[i][0] == "OP" and tokens[i][1] in "*/%":
        operator = tokens[i][1]
        i += 1

        right, i = parse_primary(tokens, i)

        left = (operator, left, right)

    return left, i

