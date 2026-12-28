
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
            # Check for a decimal point
            if i< len(expression) and expression[i] == ".":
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

        # Identify mathematical operators
        if char in "+-*/%^":
            tokens.append(("OP", char))
            i += 1
            continue

        # Identify opening parenthesis
        if char == "(":
            tokens.append(("LPAREN", char))
            i += 1
            continue

        # Identify closing parentesis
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
    """Parse numbers and expressions inside parentheses."""

    token_type, token_value = tokens[i]

    if token_type == "NUM":
        if "." in token_value:
            number = float(token_value)
        else:
            number = int(token_value)

        return number, i + 1
    
    # Parse expressions inside parentheses
    if token_type == "LPAREN":
        i += 1

        node, i = parse_expression(tokens, i)

        if tokens[i][0] != "RPAREN":
            raise ValueError("Expected closing parenthesis")

        return node, i + 1
    
    raise ValueError("Expected a number")


def parse_expression(tokens, i):
    """Parse addition and subtraction expressions."""

    left, i = parse_term(tokens, i)

    # Process addition and subtraction from left to right
    while tokens[i][0] == "OP" and tokens[i][1] in "+-":
        operator = tokens[i][1]
        i += 1

        right, i = parse_term(tokens, i)

    # Construct a binary expression tree node
        left = (operator, left, right)

    return left, i


def parse_term(tokens, i):
    """Parse explicit and implicit multiplication, division and modulo expressions."""

    left, i = parse_unary(tokens, i)

    while True:
        # Handle explicit multiplication, division and modulo
        if tokens[i][0] == "OP" and tokens[i][1] in "*/%":
            operator = tokens[i][1]
            i += 1

        # Handle implicit multiplication before an opening parenthesis
        elif tokens[i][0] == "LPAREN":
            operator = "*"

        # Handle implicit multiplication after a closing parenthesis
        elif tokens[i][0] == "NUM" and tokens[i - 1][0] == "RPAREN":
            operator = "*"

        else:
            break

        right, i = parse_unary(tokens, i)

        left = (operator, left, right)


    return left, i


def parse_power(tokens, i):
    """Parse exponentiation using right associativity."""

    left, i = parse_primary(tokens, i)

    if tokens[i][0] == "OP" and tokens[i][1] == "^":
        operator = tokens[i][1]
        i += 1

        # Recursive parsing ensures right-associative exponentiation
        # and allows negative exponents
        right, i = parse_unary(tokens, i)
    
        left = (operator, left, right)

    return left, i


def parse_unary(tokens, i):
    """Parse unary negation."""

    if tokens[i][0] == "OP" and tokens[i][1] == "-":
        i += 1

         # Recursion allows multiple consecutive negative signs
        operand, i = parse_unary(tokens, i)

        return ("NEG", operand), i

    return parse_power(tokens, i)


def parse(expression):
    """Tokenise and parse a complete mathematical expression."""

    tokens = tokenize(expression)

    node, i = parse_expression(tokens, 0)

    # Ensure the entire expression has been processed
    if tokens[i][0] != "END":
        raise ValueError("Unexpected token: " + tokens[i][1])

    return node

