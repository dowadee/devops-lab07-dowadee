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


def chunk(items, size):
    return [list(group) for group in batched(items, size)]
# test_app.py: เพิ่ม chunk ในบรรทัด from app import ... แล้วต่อท้ายไฟล์
 
def test_chunk():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
