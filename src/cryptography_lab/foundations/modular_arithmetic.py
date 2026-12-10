from cryptography_lab.foundations.number_theory import gcd_extended_euclidean


def is_congruent(a: int, b: int, modulus: int) -> bool:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")
    return (a - b) % modulus == 0

def modular_add(a: int, b: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")
    
    a_reduced = a % modulus
    b_reduced = b % modulus
    sum_reduced = a_reduced + b_reduced

    if sum_reduced >= modulus:
        sum_reduced -= modulus
        
    return sum_reduced

def modular_subtract(a: int, b: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    a_reduced = a % modulus
    b_reduced = b % modulus
    sub_reduced = a_reduced - b_reduced

    if sub_reduced < 0:
        sub_reduced += modulus

    return sub_reduced

def modular_multiply(a: int, b: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    a_reduced = a % modulus
    b_reduced = b % modulus
    prod_reduced = a_reduced * b_reduced

    quotient = prod_reduced // modulus
    remainder = prod_reduced - quotient * modulus

    return remainder

def verify_closure(modulus: int) -> bool:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    for a in range(modulus):
        for b in range(modulus):
            if not (0 <= modular_add(a, b, modulus) < modulus):
                return False
            if not (0 <= modular_subtract(a, b, modulus) < modulus):
                return False
            if not (0 <= modular_multiply(a, b, modulus) < modulus):
                return False

    return True

def verify_commutativity(modulus: int) -> bool:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    for a in range(modulus):
        for b in range(a + 1, modulus):
            if modular_add(a, b, modulus) != modular_add(b, a, modulus):
                return False
            if modular_multiply(a, b, modulus) != modular_multiply(b, a, modulus):
                return False

    return True

def verify_associativity(modulus: int) -> bool:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    for a in range(modulus):
        for b in range(modulus):
            for c in range(a + 1, modulus):
                if modular_add(
                    modular_add(
                        a, b, modulus), c, modulus) != modular_add(
                            a, modular_add(b, c, modulus), modulus):
                    return False
                if modular_multiply(
                    modular_multiply(
                        a, b, modulus), c, modulus) != modular_multiply(
                            a, modular_multiply(b, c, modulus), modulus):
                    return False

    return True

def verify_distributivity(modulus: int) -> bool:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    for a in range(modulus):
        for b in range(modulus):
            ab = modular_multiply(a, b, modulus)
            
            for c in range(b, modulus):
                ac = modular_multiply(a, c, modulus)

                if modular_multiply(
                    a, modular_add(b, c, modulus), modulus
                ) != modular_add(ab, ac, modulus):
                    return False

                if modular_multiply(
                    a, modular_subtract(b, c, modulus), modulus
                ) != modular_subtract(ab, ac, modulus):
                    return False

    return True

def verify_identity_elements(modulus: int) -> bool:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    add_identity = 0
    mul_identity = 1 % modulus

    for a in range(modulus):
        if modular_add(a, add_identity, modulus) != a:
            return False
        if modular_add(add_identity, a, modulus) != a:
            return False
        if modular_multiply(a, mul_identity, modulus) != a:
            return False
        if modular_multiply(mul_identity, a, modulus) != a:
            return False

    return True

def modular_negate(a: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    canonical = a % modulus

    if canonical == 0:
        return 0

    return modulus - canonical

def modular_inverse_brute_force(a: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    canonical = a % modulus
    identity = 1 % modulus

    for x in range(modulus):
        if modular_multiply(canonical, x, modulus) == identity:
            return x

    raise ValueError("Multiplicative inverse does not exist")

def modular_inverse_euclidean(a: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    gcd, x, _ = gcd_extended_euclidean(a, modulus)

    if gcd != 1:
        raise ValueError("Multiplicative inverse does not exist")

    return x % modulus

def modular_exponentiation_naive(
    base: int,
    exponent: int,
    modulus: int
) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    if exponent < 0:
        raise ValueError("Exponent must be non-negative")

    cumulative = 1 % modulus
    for _ in range(exponent):
        cumulative = modular_multiply(cumulative, base, modulus)

    return cumulative

def modular_exponentiation_square_and_multiply(
    base: int,
    exponent: int,
    modulus: int
) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")
    if exponent < 0:
        raise ValueError("Exponent must be non-negative")

    accumulator = 1 % modulus
    base %= modulus

    while exponent > 0:
        if exponent % 2 == 1:
            accumulator = modular_multiply(
                accumulator, base, modulus
            )

        exponent //= 2

        if exponent > 0:
            base = modular_multiply(base, base, modulus)

    return accumulator