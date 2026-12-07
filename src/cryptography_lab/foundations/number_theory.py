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