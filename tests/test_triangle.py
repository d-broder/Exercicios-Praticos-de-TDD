import pytest

from src.triangle import classify_triangle


def test_triangle_scalene_valid():
    assert classify_triangle(3, 4, 5) == "escaleno"


def test_triangle_isosceles_valid():
    assert classify_triangle(5, 5, 8) == "isosceles"


def test_triangle_equilateral_valid():
    assert classify_triangle(6, 6, 6) == "equilatero"


@pytest.mark.parametrize(
    "a,b,c",
    [
        (4, 4, 7),
        (4, 7, 4),
        (7, 4, 4),
    ],
)
def test_triangle_isosceles_permutations(a, b, c):
    assert classify_triangle(a, b, c) == "isosceles"


def test_triangle_zero_value_invalid():
    assert classify_triangle(0, 4, 5) == "invalid"


def test_triangle_negative_value_invalid():
    assert classify_triangle(-1, 4, 5) == "invalid"


def test_triangle_sum_equals_third_invalid():
    assert classify_triangle(2, 3, 5) == "invalid"


@pytest.mark.parametrize(
    "a,b,c",
    [
        (2, 3, 5),
        (2, 5, 3),
        (5, 2, 3),
    ],
)
def test_triangle_sum_equals_third_permutations_invalid(a, b, c):
    assert classify_triangle(a, b, c) == "invalid"


def test_triangle_sum_less_than_third_invalid():
    assert classify_triangle(2, 3, 6) == "invalid"


@pytest.mark.parametrize(
    "a,b,c",
    [
        (2, 3, 6),
        (2, 6, 3),
        (6, 2, 3),
    ],
)
def test_triangle_sum_less_than_third_permutations_invalid(a, b, c):
    assert classify_triangle(a, b, c) == "invalid"


def test_triangle_all_zero_invalid():
    assert classify_triangle(0, 0, 0) == "invalid"
