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