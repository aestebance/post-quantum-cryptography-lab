def is_congruent(a: int, b: int, modulus: int) -> bool:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")
    return (a - b) % modulus == 0
