import pytest

from cryptography_lab.foundations.modular_arithmetic import (
    is_congruent,
    modular_add,
    modular_inverse_brute_force,
    modular_multiply,
    modular_negate,
    modular_subtract,
    verify_associativity,
    verify_closure,
    verify_commutativity,
    verify_distributivity,
    verify_identity_elements,
    modular_inverse_euclidean,
    modular_exponentiation_naive,
    modular_exponentiation_square_and_multiply,
)


@pytest.mark.parametrize(
    "a, b, modulus, expected",
    [
        (17, 22, 5, True),
        (17, 27, 5, True),
        (17, 22, 7, False),
        (-3, 7, 5, True),
        (-3, -8, 5, True),
        (0, 0, 5, True),
        (100, 200, 1, True),
        (0, 5, 5, True),
        (0, 3, 5, False),
        (7, 7, 3, True),
    ],
)
def test_is_congruent(a, b, modulus, expected):
    assert is_congruent(a, b, modulus) is expected


@pytest.mark.parametrize("modulus", [0, -1, -5])
def test_is_congruent_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        is_congruent(17, 22, modulus)

@pytest.mark.parametrize(
    "a, b, modulus, expected",
    [
        (38, 53, 7, 0),
        (6, 6, 7, 5),
        (2, 3, 7, 5),
        (3, 4, 7, 0),
        (-3, 2, 7, 6),
        (-3, -5, 7, 6),
        (0, 0, 7, 0),
        (0, 6, 7, 6),
        (10, 20, 1, 0),
        (1, 1, 2, 0),
    ],
)
def test_modular_add(a, b, modulus, expected):
    assert modular_add(a, b, modulus) == expected


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_modular_add_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        modular_add(3, 5, modulus)

@pytest.mark.parametrize(
    "a, b, modulus, expected",
    [
        (24, 39, 7, 6),
        (6, 0, 7, 6),
        (0, 6, 7, 1),
        (5, 5, 7, 0),
        (5, 3, 7, 2),
        (-3, 2, 7, 2),
        (3, -2, 7, 5),
        (-3, -5, 7, 2),
        (0, 0, 7, 0),
        (10, 20, 1, 0),
        (0, 1, 2, 1),
        (7, 14, 7, 0),
    ],
)
def test_modular_subtract(a, b, modulus, expected):
    assert modular_subtract(a, b, modulus) == expected


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_modular_subtract_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        modular_subtract(3, 5, modulus)

@pytest.mark.parametrize(
    "a, b, modulus, expected",
    [
        (38, 53, 7, 5),
        (18, 25, 11, 10),
        (6, 6, 7, 1),
        (2, 3, 7, 6),
        (-3, 5, 7, 6),
        (3, -5, 7, 6),
        (-3, -5, 7, 1),
        (0, 5, 7, 0),
        (5, 0, 7, 0),
        (0, 0, 7, 0),
        (10, 20, 1, 0),
        (1, 1, 2, 1),
        (2, 4, 8, 0),
        (7, 14, 7, 0),
        (999, 999, 1000, 1),
    ],
)
def test_modular_multiply(a, b, modulus, expected):
    assert modular_multiply(a, b, modulus) == expected


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_modular_multiply_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        modular_multiply(3, 5, modulus)

@pytest.mark.parametrize(
    "modulus",
    [1, 2, 3, 7, 8, 11, 12, 100],
)
def test_verify_closure(modulus):
    assert verify_closure(modulus) is True


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_verify_closure_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        verify_closure(modulus)

@pytest.mark.parametrize("modulus", [1, 2, 3, 7, 8, 11, 12, 100])
def test_verify_commutativity(modulus):
    assert verify_commutativity(modulus) is True


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_verify_commutativity_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        verify_commutativity(modulus)

@pytest.mark.parametrize("modulus", [1, 2, 3, 7, 8, 11, 12, 20])
def test_verify_associativity(modulus):
    assert verify_associativity(modulus) is True


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_verify_associativity_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        verify_associativity(modulus)

@pytest.mark.parametrize("modulus", [1, 2, 3, 7, 8, 11, 12, 20])
def test_verify_distributivity(modulus):
    assert verify_distributivity(modulus) is True


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_verify_distributivity_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        verify_distributivity(modulus)

@pytest.mark.parametrize("modulus", [1, 2, 3, 7, 8, 11, 12, 100])
def test_verify_identity_elements(modulus):
    assert verify_identity_elements(modulus) is True


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_verify_identity_elements_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        verify_identity_elements(modulus)

@pytest.mark.parametrize("a, modulus, expected", [
    (3, 7, 4),
    (4, 7, 3),
    (0, 7, 0),
    (1, 7, 6),
    (6, 7, 1),
    (-3, 7, 3),
    (-17, 7, 3),
    (17, 7, 4),
    (14, 7, 0),
    (-14, 7, 0),
    (25, 1, 0),
    (1, 2, 1),
    (4, 8, 4),
    (999, 1000, 1),
])
def test_modular_negate(a, modulus, expected):
    result = modular_negate(a, modulus)

    assert result == expected
    assert 0 <= result < modulus
    assert modular_add(a, result, modulus) == 0
    assert modular_negate(result, modulus) == a % modulus


@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_modular_negate_invalid_modulus(modulus):
    with pytest.raises(ValueError):
        modular_negate(3, modulus)

@pytest.mark.parametrize("a, modulus, expected", [
    (3, 7, 5),
    (4, 7, 2),
    (1, 7, 1),
    (6, 7, 6),
    (3, 8, 3),
    (5, 8, 5),
    (7, 8, 7),
    (7, 15, 13),
    (17, 7, 5),
    (-3, 7, 2),
    (-4, 7, 5),
    (1, 2, 1),
    (5, 1, 0),
    (0, 1, 0),
])
def test_modular_inverse_brute_force(a, modulus, expected):
    result = modular_inverse_brute_force(a, modulus)

    assert result == expected
    assert 0 <= result < modulus
    assert modular_multiply(a, result, modulus) == 1 % modulus

@pytest.mark.parametrize("a, modulus", [
    (0, 7),
    (2, 8),
    (4, 8),
    (6, 15),
    (7, 7),
    (14, 7),
    (-2, 8),
    (0, 2),
])
def test_modular_inverse_brute_force_no_inverse(a, modulus):
    with pytest.raises(
        ValueError, match="Multiplicative inverse does not exist"
    ):
        modular_inverse_brute_force(a, modulus)

@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_modular_inverse_brute_force_invalid_modulus(modulus):
    with pytest.raises(ValueError, match="Modulus must be positive"):
        modular_inverse_brute_force(3, modulus)

@pytest.mark.parametrize(
    "a, modulus, expected",
    [
        (3, 7, 5),
        (4, 7, 2),
        (1, 7, 1),
        (6, 7, 6),
        (3, 8, 3),
        (5, 8, 5),
        (7, 8, 7),
        (7, 15, 13),
        (17, 7, 5),
        (-3, 7, 2),
        (-4, 7, 5),
        (1, 2, 1),
        (5, 1, 0),
        (0, 1, 0),
        (43, 17, 2),
        (17, 3120, 2753),
    ],
)
def test_modular_inverse_euclidean(a, modulus, expected):
    result = modular_inverse_euclidean(a, modulus)

    assert result == expected
    assert 0 <= result < modulus
    assert modular_multiply(a, result, modulus) == 1 % modulus

@pytest.mark.parametrize(
    "a, modulus",
    [
        (0, 7),
        (2, 8),
        (4, 8),
        (6, 15),
        (7, 7),
        (14, 7),
        (-2, 8),
        (0, 2),
    ],
)
def test_modular_inverse_euclidean_nonexistent(a, modulus):
    with pytest.raises(
        ValueError, match="Multiplicative inverse does not exist"
    ):
        modular_inverse_euclidean(a, modulus)

@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_modular_inverse_euclidean_invalid_modulus(modulus):
    with pytest.raises(ValueError, match="Modulus must be positive"):
        modular_inverse_euclidean(3, modulus)

@pytest.mark.parametrize("bits", [256, 512, 1024, 2048])
def test_modular_inverse_euclidean_large_numbers(bits):
    modulus = 2**bits
    a = 3

    result = modular_inverse_euclidean(a, modulus)

    assert 0 <= result < modulus
    assert modular_multiply(a, result, modulus) == 1

@pytest.mark.parametrize(
    "base, exponent, modulus, expected",
    [
        (3, 5, 7, 5),
        (5, 6, 13, 12),
        (2, 10, 7, 2),
        (2, 100, 13, 3),
        (7, 3, 7, 0),
        (0, 5, 7, 0),
        (1, 100, 7, 1),
        (-3, 3, 7, 1),
        (-3, 4, 7, 4),
        (5, 0, 7, 1),
        (0, 0, 7, 1),
        (5, 0, 1, 0),
        (5, 10, 1, 0),
        (100, 1, 7, 2),
        (2**256, 10, 2**128 - 1, 1),
    ],
)
def test_modular_exponentiation_naive(
    base, exponent, modulus, expected
):
    result = modular_exponentiation_naive(
        base, exponent, modulus
    )

    assert result == expected
    assert 0 <= result < modulus
    assert result == pow(base, exponent, modulus)

@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_modular_exponentiation_naive_invalid_modulus(modulus):
    with pytest.raises(ValueError, match="Modulus must be positive"):
        modular_exponentiation_naive(3, 5, modulus)

@pytest.mark.parametrize("exponent", [-1, -5, -100])
def test_modular_exponentiation_naive_invalid_exponent(exponent):
    with pytest.raises(ValueError, match="Exponent must be non-negative"):
        modular_exponentiation_naive(3, exponent, 7)

@pytest.mark.parametrize(
    "base, exponent, modulus, expected",
    [
        (3, 5, 7, 5),
        (5, 6, 13, 12),
        (5, 11, 13, 8),
        (7, 13, 19, 7),
        (11, 25, 23, 20),
        (2, 10, 7, 2),
        (2, 100, 13, 3),
        (7, 3, 7, 0),
        (0, 5, 7, 0),
        (1, 100, 7, 1),
        (-3, 3, 7, 1),
        (-3, 4, 7, 4),
        (5, 0, 7, 1),
        (0, 0, 7, 1),
        (5, 0, 1, 0),
        (5, 10, 1, 0),
        (100, 1, 7, 2),
    ],
)
def test_modular_exponentiation_square_and_multiply(
    base, exponent, modulus, expected
):
    result = modular_exponentiation_square_and_multiply(
        base, exponent, modulus
    )

    assert result == expected
    assert 0 <= result < modulus
    assert result == pow(base, exponent, modulus)

@pytest.mark.parametrize("modulus", [0, -1, -7])
def test_square_and_multiply_invalid_modulus(modulus):
    with pytest.raises(ValueError, match="Modulus must be positive"):
        modular_exponentiation_square_and_multiply(
            3, 5, modulus
        )

@pytest.mark.parametrize("exponent", [-1, -5, -100])
def test_square_and_multiply_invalid_exponent(exponent):
    with pytest.raises(
        ValueError, match="Exponent must be non-negative"
    ):
        modular_exponentiation_square_and_multiply(
            3, exponent, 7
        )

@pytest.mark.parametrize("bits", [256, 512, 1024, 2048])
def test_square_and_multiply_large_integers(bits):
    base = 2**bits - 3
    exponent = 2**bits - 1
    modulus = 2**bits - 17

    result = modular_exponentiation_square_and_multiply(
        base, exponent, modulus
    )

    assert 0 <= result < modulus
    assert result == pow(base, exponent, modulus)