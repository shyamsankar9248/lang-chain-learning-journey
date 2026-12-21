# fib.py
"""
Fibonacci series generator.

Provides a function `fibonacci_upto(limit)` that returns a list of Fibonacci numbers
that are less than or equal to the given `limit`.

The module can also be run as a script:
    python fib.py <limit>
which prints the series to stdout.
"""

def fibonacci_upto(limit: int) -> list[int]:
    """Return a list of Fibonacci numbers up to (and including) `limit`.

    Args:
        limit: The maximum value for the Fibonacci numbers.

    Returns:
        A list of Fibonacci numbers <= limit.
    """
    if limit < 0:
        raise ValueError("limit must be non‑negative")
    series = []
    a, b = 0, 1
    while a <= limit:
        series.append(a)
        a, b = b, a + b
    return series


def main():
    import sys
    if len(sys.argv) != 2:
        print("Usage: python fib.py <non‑negative integer limit>")
        sys.exit(1)
    try:
        limit = int(sys.argv[1])
    except ValueError:
        print("The limit must be an integer.")
        sys.exit(1)
    try:
        series = fibonacci_upto(limit)
    except ValueError as e:
        print(e)
        sys.exit(1)
    print(series)


if __name__ == "__main__":
    main()
