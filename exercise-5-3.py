"""Compute factorial using for loop and while loop, then compare clarity.

Run without args to execute demo tests. Use `-i` or `--interactive` to prompt for input.
"""

from __future__ import annotations
import sys
from typing import Union

Number = Union[int]


def factorial_for(n: int) -> int:
    """Compute factorial of n using a for loop.

    Assumes n is a non-negative integer.
    """
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def factorial_while(n: int) -> int:
    """Compute factorial of n using a single while loop."""
    result = 1
    i = 1
    while i <= n:
        result *= i
        i += 1
    return result


def _demo() -> None:
    tests = [0, 1, 5, 7]
    print("Factorial demo tests:\n")
    for t in tests:
        f_for = factorial_for(t)
        f_while = factorial_while(t)
        expected = f_for  # both implementations should match
        print(f"n={t}: for -> {f_for}, while -> {f_while}, expected -> {expected}")
        assert f_for == f_while == expected

    print("\nAll demo tests passed.\n")

    # Quick syntactic clarity comparison printed for the user
    print("Syntactic clarity comparison:")
    print("- For-loop: concise, directly expresses iteration over the multiplicative range.")
    print("- While-loop: more verbose; requires manual index initialization and increment.")
    print("Conclusion: the for-loop version is generally clearer and less error-prone for this task.")


def _interactive() -> None:
    try:
        raw = input("Enter a non-negative integer: ")
        n = int(raw)
    except ValueError:
        print("Please enter a valid integer.")
        return
    if n < 0:
        print("Factorial is undefined for negative integers.")
        return

    print(f"factorial_for({n}) = {factorial_for(n)}")
    print(f"factorial_while({n}) = {factorial_while(n)}")


if __name__ == "__main__":
    if "-i" in sys.argv or "--interactive" in sys.argv:
        _interactive()
    else:
        _demo()
