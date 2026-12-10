import pytest

from cryptography_lab.foundations.number_theory import (
    gcd_brute_force,
    gcd_euclidean,
    gcd_extended_euclidean,
    sieve_of_eratosthenes,
    is_prime_trial_division,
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

@pytest.mark.parametrize(
    "limit, expected",
    [
        (-10, []),
        (-1, []),
        (0, []),
        (1, []),
        (2, [2]),
        (3, [2, 3]),
        (4, [2, 3]),
        (5, [2, 3, 5]),
        (10, [2, 3, 5, 7]),
        (20, [2, 3, 5, 7, 11, 13, 17, 19]),
        (30, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]),
        (49, [2, 3, 5, 7, 11, 13, 17, 19, 23,
              29, 31, 37, 41, 43, 47]),
    ],
)
def test_sieve_of_eratosthenes(limit, expected):
    assert sieve_of_eratosthenes(limit) == expected

@pytest.mark.parametrize(
    "limit, expected_count",
    [
        (100, 25),
        (1_000, 168),
        (10_000, 1_229),
        (100_000, 9_592),
        (1_000_000, 78_498),
    ],
)
def test_sieve_prime_count(limit, expected_count):
    assert len(sieve_of_eratosthenes(limit)) == expected_count

@pytest.mark.parametrize(
    "number",
    [
        2,
        3,
        5,
        7,
        13,
        17,
        97,
        101,
        997,
        7919,
        104729,
        2147483647,
    ],
)
def test_is_prime_trial_division_prime(number: int) -> None:
    assert is_prime_trial_division(number) is True

@pytest.mark.parametrize(
    "number",
    [
        4,
        6,
        9,
        15,
        21,
        25,
        49,
        77,
        121,
        221,
        561,
        1024,
        104729**2,
    ],
)
def test_is_prime_trial_division_composite(number: int) -> None:
    assert is_prime_trial_division(number) is False

@pytest.mark.parametrize(
    "number",
    [-100, -7, -1, 0, 1],
)
def test_is_prime_trial_division_below_two(number: int) -> None:
    assert is_prime_trial_division(number) is False