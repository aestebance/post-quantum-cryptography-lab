from math import isqrt

def gcd_brute_force(a: int, b: int) -> int:
    if a == 0:
        return abs(b)
    if b == 0:
        return abs(a)

    a, b = abs(a), abs(b)

    for i in range(min(a, b), 0, -1):
        if a % i == 0 and b % i == 0:
            return i

def gcd_euclidean(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a

def gcd_extended_euclidean(a: int, b: int) -> tuple[int, int, int]:
    if a == 0 and b == 0:
        return 0, 0, 0

    x0, y0, x1, y1 = 1, 0, 0, 1
    while b != 0:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    if a < 0:
        a, x0, y0 = -a, -x0, -y0
    return a, x0, y0

def sieve_of_eratosthenes(limit: int) -> list[int]:
    if limit < 2:
        return []

    primes = [True] * (limit + 1)
    primes[0] = primes[1] = False
    for i in range(2, isqrt(limit) + 1):
        if primes[i]:
            for j in range(i * i, limit + 1, i):
                primes[j] = False
    return [i for i in range(2, limit + 1) if primes[i]]

def is_prime_trial_division(number: int) -> bool:
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    for i in range(3, isqrt(number) + 1, 2):
        if number % i == 0:
            return False
    return True