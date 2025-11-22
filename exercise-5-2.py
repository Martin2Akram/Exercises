"""Print even numbers between 1 and 50.

Two implementations:
- `for_range_if()` uses `for` with `range()` and an `if` to check evenness.
- `while_single_loop()` implements the same using a single `while` loop.

Run the script to see both outputs.
"""

def for_range_if():
    """Print evens between 1 and 50 using for + range + if."""
    print("Evens using for+range+if:")
    for n in range(1, 51):
        if n % 2 == 0:
            print(n, end=" ")
    print("\n")


def while_single_loop():
    """Print evens between 1 and 50 using a single while loop.

    This uses a single loop and checks/increments appropriately.
    """
    print("Evens using single while loop:")
    n = 1
    while n <= 50:
        if n % 2 == 0:
            print(n, end=" ")
        n += 1
    print("\n")


if __name__ == "__main__":
    for_range_if()
    while_single_loop()
