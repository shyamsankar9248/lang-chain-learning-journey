def fibonacci_upto(limit):
    """Return a list of Fibonacci numbers less than or equal to *limit*.

    The sequence starts with 0, 1, 1, 2, 3, ...
    """
    a, b = 0, 1
    result = []
    while a <= limit:
        result.append(a)
        a, b = b, a + b
    return result


if __name__ == "__main__":
    try:
        n = int(input("Enter the upper limit: "))
    except Exception:
        print("Invalid input. Please enter an integer.")
    else:
        series = fibonacci_upto(n)
        print("Fibonacci series up to", n, ":", " ".join(map(str, series)))
