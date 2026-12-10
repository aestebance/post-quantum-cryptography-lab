import secrets

from cryptography_lab.foundations.modular_arithmetic import (
    modular_exponentiation_square_and_multiply,
    modular_multiply,
)

def is_prime_miller_rabin(number: int, rounds: int = 64) -> bool:
    if rounds <= 0:
        raise ValueError("Number of rounds must be positive")
    if number < 2:
        return False

    if number == 2 or number == 3:
        return True
    if number % 2 == 0:
        return False

    s = 0
    d = number - 1
    while d % 2 == 0:
        d //= 2
        s += 1

    for _ in range(rounds):
        a = secrets.randbelow(number - 3) + 2
        x = modular_exponentiation_square_and_multiply(a, d, number)
        if x == 1 or x == number - 1:
            continue
        for _ in range(s - 1):
            x = modular_multiply(x, x, number)
            if x == number - 1:
                break
            if x == 1:
                return False
        else:
            return False

    return True

    