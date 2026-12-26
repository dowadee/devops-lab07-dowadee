from itertools import batched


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


def chunk(items, size):              # เพิ่มท้ายไฟล์
    return [list(group) for group in batched(items, size)]