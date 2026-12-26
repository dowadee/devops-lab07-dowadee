def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def power(a, b):
    return a**b


def chunk(items, size):
    return [items[i : i + size] for i in range(0, len(items), size)]
