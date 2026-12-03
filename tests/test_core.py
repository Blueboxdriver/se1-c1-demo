"""Five unit tests run by the CI pipeline."""
import pytest

from calculator import add, subtract, multiply, divide, average


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(-3, 4) == -12


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(1, 0)


def test_average():
    assert average([80, 90, 100]) == 90
