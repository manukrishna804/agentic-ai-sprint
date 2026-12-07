import pytest

from src.tools import (
    calculator,
    power,
    square_root,
    percentage,
    statistics_tool,
)


def test_addition():
    assert calculator(10, 20, "add") == 30


def test_multiplication():
    assert calculator(5, 4, "multiply") == 20


def test_division():
    assert calculator(20, 4, "divide") == 5


def test_division_by_zero():
    with pytest.raises(ValueError):
        calculator(10, 0, "divide")


def test_power():
    assert power(2, 5) == 32


def test_square_root():
    assert square_root(144) == 12


def test_percentage():
    assert percentage(200, 15) == 30


def test_mean():
    assert statistics_tool([10, 20, 30], "mean") == 20


def test_median():
    assert statistics_tool([10, 20, 30], "median") == 20