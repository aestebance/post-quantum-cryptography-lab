import pytest

from cryptography_lab.foundations.number_theory import (
    gcd_brute_force,
    gcd_euclidean,
    gcd_extended_euclidean,
)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (24, 36, 12),
        (36, 24, 12),
        (12, 18, 6),
        (48, 18, 6),
        (17, 13, 1),
        (17, 17, 17),
        (100, 25, 25),
        (25, 100, 25),
        (1, 100, 1),
        (1, 1, 1),
        (-24, 36, 12),
        (24, -36, 12),
        (-24, -36, 12),
        (0, 15, 15),
        (15, 0, 15),
        (0, -15, 15),
        (-15, 0, 15),
        (0, 0, 0),
    ],
)
def test_gcd_brute_force(a, b, expected):
    assert gcd_brute_force(a, b) == expected

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (24, 36, 12),
        (36, 24, 12),
        (12, 18, 6),
        (48, 18, 6),
        (17, 13, 1),
        (17, 17, 17),
        (100, 25, 25),
        (25, 100, 25),
        (1, 100, 1),
        (1, 1, 1),
        (-24, 36, 12),
        (24, -36, 12),
        (-24, -36, 12),
        (0, 15, 15),
        (15, 0, 15),
        (0, -15, 15),
        (-15, 0, 15),
        (0, 0, 0),
        (1071, 462, 21),
        (2**256, 2**256 + 1, 1),
        (2**1024, 2**512, 2**512),
        (2**2048, 2**2048 + 1, 1),
    ],
)
def test_gcd_euclidean(a, b, expected):
    assert gcd_euclidean(a, b) == expected

@pytest.mark.parametrize(
    "a, b, expected_gcd",
    [
        (17, 7, 1),
        (43, 17, 1),
        (48, 18, 6),
        (18, 48, 6),
        (1071, 462, 21),
        (17, 17, 17),
        (1, 1, 1),
        (-48, 18, 6),
        (48, -18, 6),
        (-48, -18, 6),
        (15, 0, 15),
        (0, 15, 15),
        (-15, 0, 15),
        (0, -15, 15),
        (0, 0, 0),
        (2**256, 2**256 + 1, 1),
        (2**1024, 2**512, 2**512),
        (2**2048, 2**2048 + 1, 1),
    ],
)
def test_gcd_extended_euclidean(a, b, expected_gcd):
    gcd, x, y = gcd_extended_euclidean(a, b)

    assert gcd == expected_gcd
    assert gcd >= 0
    assert a * x + b * y == gcd


def test_gcd_extended_euclidean_both_zero():
    assert gcd_extended_euclidean(0, 0) == (0, 0, 0)