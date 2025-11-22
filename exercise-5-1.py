"""Exercise: Find largest of three numbers.

Contains two implementations:
- `largest_nested(a, b, c)` uses only nested if statements.
- `largest_logical(a, b, c)` uses logical `and`/`or` to simplify the checks.

Running this file prints demo test outputs (non-interactive).
"""

from __future__ import annotations
import sys
from typing import Union

Number = Union[int, float]


def largest_nested(a: Number, b: Number, c: Number) -> Number:
    """Return largest of a, b, c using only nested if statements.

    The logic uses no `and`/`or` or `elif` — only nested `if` and `else`.
    """
    if a >= b:
        if a >= c:
            return a
        else:
            return c
    else:
        if b >= c:
            return b
        else:
            return c


def largest_logical(a: Number, b: Number, c: Number) -> Number:
    """Return largest using logical operators `and`/`or` to simplify checks."""
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


def _run_demo() -> None:
    tests = [
        (3, 7, 5),
        (10, 10, 2),
        (-1, -5, -3),
        (4.5, 4.5, 4.5),
    ]

    print("Demo tests for largest_nested and largest_logical:\n")
    for a, b, c in tests:
        ln = largest_nested(a, b, c)
        ll = largest_logical(a, b, c)
        expected = max(a, b, c)
        print(f"Inputs: {a}, {b}, {c} -> nested: {ln}, logical: {ll}, expected: {expected}")
        assert ln == expected, "nested result mismatch"
        assert ll == expected, "logical result mismatch"

    print("\nAll demo tests passed.")


def _interactive_prompt() -> None:
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        c = float(input("Enter third number: "))
    except ValueError:
        print("Invalid input — please enter numeric values.")
        return

    print("Largest (nested if):", largest_nested(a, b, c))
    print("Largest (logical):", largest_logical(a, b, c))


if __name__ == "__main__":
    # If user passes '-i' run interactive prompt, otherwise run demo tests.
    if "-i" in sys.argv or "--interactive" in sys.argv:
        _interactive_prompt()
    else:
        _run_demo()
