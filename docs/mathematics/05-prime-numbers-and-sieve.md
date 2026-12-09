# Prime Numbers and Sieve of Eratosthenes

## Definitions and properties
A prime is an integer p > 1 whose only positive divisors are 1 and p. A composite integer is an integer greater than 1 that is not prime. Neither 0 nor 1 is prime. Two is the only even prime. Distinct primes are coprime.

Every integer greater than 1 has a unique prime factorization up to ordering (fundamental theorem of arithmetic). For example, 1260 = 2² × 3² × 5 × 7.

If a composite N = ab had both factors greater than sqrt(N), their product would exceed N. Thus it has a prime divisor at most sqrt(N). Trial division needs at most O(sqrt(N)) candidate checks, exponential in the bit length n: O(2^(n/2)).

## Infinitude and distribution
Suppose p1,...,pk were all primes. Their product plus one has remainder 1 modulo each listed prime. Its prime factors must therefore include a prime outside the list, a contradiction. The product plus one need not itself be prime.

The prime counting function π(x) counts primes at most x. The prime number theorem states π(x) ~ x/ln(x). For large n, a uniformly sampled n-bit integer is prime with probability approximately 1/(n ln 2); restricting to odd candidates approximately doubles this probability. The expected number of independent odd candidates is approximately n ln(2)/2 (355 for 1024 bits). This is not the total runtime: candidate generation and primality testing also have costs.

## Sieve of Eratosthenes
Maintain flags for integers 0 through N, excluding 0 and 1. For each unmarked p from 2 through floor(sqrt(N)), mark multiples starting at p² with stride p. Return unmarked integers from 2 through N in ascending order.

Starting at p² is sufficient because every earlier multiple kp, 2 <= k < p, has a prime factor smaller than p and has already been marked. Stopping at sqrt(N) is sufficient because every composite at most N has a prime factor at most sqrt(N). No prime is marked, because every marked integer is a product of two integers greater than 1.

## Python implementation
`src/cryptography_lab/foundations/number_theory.py`

```python
from math import isqrt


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
```

## Complexity
For each processed prime p, the number of marking operations is floor(N/p) - p + 1. The total is bounded above by N times the sum of reciprocals of primes up to sqrt(N). Mertens' second theorem gives sum(1/p, p <= x) = ln ln x + B1 + o(1), with B1 approximately 0.261497. Since ln ln sqrt(N) = ln ln N - ln 2, the standard unit-cost time bound is O(N log log N), including initialization and output scanning. Auxiliary space is Θ(N) flags. For n-bit N, these become O(2^n log n) time and Θ(2^n) auxiliary flag storage. Python lists store references, not packed bits. These are unit-cost bounds, not a full bit-operation analysis.

## Cryptographic relevance
Enumerating all 1024-bit primes is infeasible: even one bit per candidate up to 2^1024 - 1 requires 2^1021 bytes. A small-prime sieve can instead supply divisors for prefiltering random candidates before stronger primality tests. Miller–Rabin will be studied in unit 1.7. Use established cryptographic libraries and secure randomness in production.

## Validation
Tests cover small limits, inclusive boundaries, prime squares, and known counts π(100)=25, π(1000)=168, π(10000)=1229, π(100000)=9592, π(1000000)=78498. The learner reported 264 passing tests in total, 18 more than the previous unit; the exact additional test beyond the 17 proposed cases was not inspected.
