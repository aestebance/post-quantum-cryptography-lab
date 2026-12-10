import pytest
import secrets

from cryptography_lab.foundations.primality import (
    is_prime_miller_rabin,
)

@pytest.mark.parametrize(
    "number",
    [
        2,
        3,
        5,
        7,
        13,
        17,
        41,
        97,
        101,
        997,
        7919,
        104729,
        2147483647,
    ],
)
def test_is_prime_miller_rabin_prime(number: int) -> None:
    assert is_prime_miller_rabin(number) is True

@pytest.mark.parametrize(
    "number, base",
    [
        (9, 2),
        (15, 2),
        (21, 2),
        (25, 2),
        (49, 2),
        (77, 2),
        (121, 2),
        (221, 2),
        (341, 2),
        (561, 2),
        (2047, 3),
    ],
)
def test_is_prime_miller_rabin_composite(
    number: int,
    base: int,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        secrets,
        "randbelow",
        lambda _: base - 2,
    )

    assert is_prime_miller_rabin(number, rounds=1) is False

def test_is_prime_miller_rabin_strong_liar(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(secrets, "randbelow", lambda _: 0)

    assert is_prime_miller_rabin(2047, rounds=1) is True

def test_is_prime_miller_rabin_liar_then_witness(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    bases = iter([2, 3])

    monkeypatch.setattr(
        secrets,
        "randbelow",
        lambda _: next(bases) - 2,
    )

    assert is_prime_miller_rabin(2047, rounds=2) is False

@pytest.mark.parametrize(
    "number",
    [-100, -7, -1, 0, 1],
)
def test_is_prime_miller_rabin_below_two(number: int) -> None:
    assert is_prime_miller_rabin(number) is False

@pytest.mark.parametrize(
    "number",
    [4, 6, 8, 100, 1024, 2**256, 2**1024, 2**2048],
)
def test_is_prime_miller_rabin_even(number: int) -> None:
    assert is_prime_miller_rabin(number) is False

@pytest.mark.parametrize(
    "rounds",
    [0, -1, -64],
)
def test_is_prime_miller_rabin_invalid_rounds(rounds: int) -> None:
    with pytest.raises(
        ValueError,
        match="Number of rounds must be positive",
    ):
        is_prime_miller_rabin(97, rounds=rounds)

@pytest.mark.parametrize(
    "number, expected",
    [
        (-7, False),
        (0, False),
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (1024, False),
    ],
)
def test_is_prime_miller_rabin_early_return(
    number: int,
    expected: bool,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def unexpected_random_call(_: int) -> int:
        pytest.fail("Random base generation should not be called")

    monkeypatch.setattr(
        secrets,
        "randbelow",
        unexpected_random_call,
    )

    assert is_prime_miller_rabin(number) is expected

@pytest.mark.parametrize(
    "exponent",
    [127, 521, 607, 1279, 2203],
)
def test_is_prime_miller_rabin_large_prime(
    exponent: int,
) -> None:
    number = 2**exponent - 1

    assert number.bit_length() == exponent
    assert is_prime_miller_rabin(number) is True

@pytest.mark.parametrize(
    "bits",
    [256, 512, 1024, 2048],
)
def test_is_prime_miller_rabin_large_composite(
    bits: int,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    number = 2**bits - 7

    assert number.bit_length() == bits
    assert number % 3 == 0

    monkeypatch.setattr(secrets, "randbelow", lambda _: 1)

    assert is_prime_miller_rabin(number, rounds=1) is False