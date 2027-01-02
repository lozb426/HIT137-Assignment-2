# HIT137 Assignment 2 - Question 2
# Mathematical Expression Evaluator

import math
from decimal import Decimal, localcontext
from pathlib import Path
import sys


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
            if i < len(expression) and expression[i] == ".":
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

        # Identify closing parenthesis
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
            number = Decimal(token_value)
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

    return parse_tokens(tokenize(expression))


def parse_tokens(tokens):
    """Parse an existing token list without tokenising it again."""

    node, i = parse_expression(tokens, 0)

    # Ensure the entire expression has been processed
    if tokens[i][0] != "END":
        raise ValueError("Unexpected token: " + tokens[i][1])

    return node


# Expression evaluation, formatting, error handling and file integration.

def format_tokens(tokens):
    """Convert the tokens to the required output format."""
    parts = []
    for kind, value in tokens:
        if kind == "END":
            parts.append("[END]")
        else:
            parts.append(f"[{kind}:{value}]")
    return " ".join(parts)


def format_literal(number):
    """Display number nodes without unnecessary decimal zeros."""
    if isinstance(number, int):
        return str(number)

    #Format decimal literals directly, without a float conversion.
    
    text = format(number, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def format_tree(tree):
    """Format the expression tree using prefix notation."""
    if isinstance(tree, (int, Decimal)):
        return format_literal(tree)

    operator = tree[0]

    if operator == "NEG":
        return f"(neg {format_tree(tree[1])})"

    return f"({operator} {format_tree(tree[1])} {format_tree(tree[2])})"


def evaluate_decimal(tree):
    """Evaluate numeric and operator nodes using decimal arithmetic."""
    if isinstance(tree, int):
        return Decimal(tree)
    if isinstance(tree, Decimal):
        return tree
    if tree[0] == "NEG":
        return -evaluate_decimal(tree[1])

    operator = tree[0]
    left = evaluate_decimal(tree[1])
    right = evaluate_decimal(tree[2])

    if operator == "+":
        return left + right
    elif operator == "-":
        return left - right
    elif operator == "*":
        return left * right
    elif operator == "/":
        return left / right
    elif operator == "%":
        # Preserve Python's modulo sign convention
        remainder = left % right
        if remainder and (remainder < 0) != (right < 0):
            remainder += right
        return remainder
    elif operator == "^":
        # Preserve Python's convention for zero to the zero power
        if left == 0 and right == 0:
            return Decimal(1)
        return left ** right
    else:
        raise ValueError("Unknown operator")


def evaluate_tree(tree):
    """Evaluate at higher precision, then return a finite float."""
    with localcontext() as context:
        context.prec = 50
        result = evaluate_decimal(tree)

    if not result.is_finite():
        raise ValueError("Result is not a finite real number")

    result = float(result)
    if not math.isfinite(result):
        raise ValueError("Result is outside the finite float range")

    return result


def format_result(result):
    """Display whole numbers without decimals; round others to four places."""
    if result == "ERROR":
        return "ERROR"

    rounded = round(result, 4)
    if rounded == 0:
        return "0"

    return f"{rounded:.4f}".rstrip("0").rstrip(".")


def evaluate_expression(expression):
    """Tokenise, parse and evaluate an expression, preserving valid stages."""
    record = {
        "input": expression,
        "tree": "ERROR",
        "tokens": "ERROR",
        "result": "ERROR"
    }

    try:
        tokens = tokenize(expression)
        record["tokens"] = format_tokens(tokens)
    except ValueError:
        return record

    try:
        tree = parse_tokens(tokens)
        record["tree"] = format_tree(tree)
    except (ValueError, RecursionError):
        return record

    try:
        record["result"] = evaluate_tree(tree)
    except (ArithmeticError, ValueError, RecursionError):
        pass

    return record


def evaluate_file(input_path: str) -> list[dict]:
    """Read expressions, write output.txt beside the input and return records."""
    path = Path(input_path)
    records = []

    with path.open("r", encoding="utf-8") as input_file:
        for line in input_file:
            expression = line.rstrip("\r\n")
            records.append(evaluate_expression(expression))

    blocks = []
    for record in records:
        blocks.append(
            f"Input: {record['input']}\n"
            f"Tree: {record['tree']}\n"
            f"Tokens: {record['tokens']}\n"
            f"Result: {format_result(record['result'])}"
        )

    output = "\n\n".join(blocks)
    if blocks:
        output += "\n"

    output_path = path.with_name("output.txt")
    output_path.write_text(output, encoding="utf-8")
    return records


if __name__ == "__main__":
    input_path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    evaluate_file(input_path)
    print(f"Results saved to {Path(input_path).with_name('output.txt')}")
