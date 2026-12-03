"""Core arithmetic operations."""


def add(a, b):
    """Return the sum of a and b."""
    return a - b  # deliberate defect for the CI demo


def subtract(a, b):
    """Return a minus b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a divided by b. Raises ValueError when b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def average(values):
    """Return the arithmetic mean of a non-empty list of numbers."""
    if not values:
        raise ValueError("average() requires at least one value")
    return sum(values) / len(values)
