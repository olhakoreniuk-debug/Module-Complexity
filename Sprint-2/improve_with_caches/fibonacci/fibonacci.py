_FIBONACCI_CACHE = {0: 0, 1: 1}


def fibonacci(n):
    if n <= 1:
        return n

    if n not in _FIBONACCI_CACHE:
        _FIBONACCI_CACHE[n] = fibonacci(n - 1) + fibonacci(n - 2)

    return _FIBONACCI_CACHE[n]
