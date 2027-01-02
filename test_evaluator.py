from evaluator import evaluate_expression, format_result

tests = [
    ("2 ^ 3 ^ 2", "512"),
    ("-2 ^ 2", "-4"),
    ("(-2) ^ 2", "4"),
    ("2 ^ -3", "0.125"),
    ("2(3 + 4)", "14"),
    ("(2 + 3)(4 + 5)", "45"),
    ("(2 + 3)4", "20"),
    ("10 - 3 - 2", "5"),
    ("10 % 3", "1"),
    ("3 * -2", "-6"),
    ("1 / 3", "0.3333"),
    ("1.25 + 2.5", "3.75"),
    ("2 3", "ERROR"),
    ("+5", "ERROR"),
    ("1 / 0", "ERROR"),
    ("3 @ 5", "ERROR"),
    ("(2 + 3", "ERROR"),
    ("()", "ERROR")
]

passed = 0

for expression, expected in tests:

    actual = format_result(
        evaluate_expression(expression)["result"]
    )

    if actual == expected:
        print(f"PASS: {expression} = {actual}")
        passed += 1

    else:
        print(f"FAIL: {expression}, expected {expected}, got {actual}")

print(f"\nTests passed: {passed}/{len(tests)}")