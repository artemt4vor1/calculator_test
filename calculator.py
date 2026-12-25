def calculator(a, b, operation):
    if operation == 'add':
        return a + b
    if operation == 'subtract':
        return a - b
    if operation == 'multiply':
        return a * b
    if operation == 'divide':
        return a / b
    raise ValueError(f"Неизвестная операция: {operation}")


def is_even(num):
    return num % 2 == 0


def safe_divide(a, b):
    if b == 0:
        raise ZeroDivisionError("деление на ноль")
    return a / b