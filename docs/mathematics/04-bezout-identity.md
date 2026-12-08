# Bézout's Identity and the Extended Euclidean Algorithm

## 1. Bézout's identity
For integers a and b, not both zero, there exist integers x and y such that

$$ax+by=\gcd(a,b).$$

The coefficients need not be unique. For example, 48(-1)+18(3)=6.

## 2. Modular multiplicative inverses
If gcd(a,m)=1, Bézout's identity gives ax+my=1. Reducing modulo m yields ax ≡ 1 (mod m), so the canonical inverse is x % m. Conversely, any common divisor of a and m must divide 1 if an inverse exists. Thus coprimality is necessary and sufficient. For m=1, the canonical identity and inverse are both zero under our convention.

## 3. Back substitution
For 17 and 7:

- 17 = 7·2 + 3
- 7 = 3·2 + 1
- 3 = 1·3 + 0

Substitute backwards: 1 = 7 − 2(17 − 2·7) = −2·17 + 5·7. The inverse of 17 modulo 7 is 5.

## 4. Extended Euclidean algorithm
Maintain two consecutive rows (r,x,y), initially (a,1,0) and (b,0,1). Each row satisfies r=ax+by for the original operands. Compute q by integer division and update each component using previous − q·current.

| Remainder | Quotient | x | y |
|---:|---:|---:|---:|
| 43 | — | 1 | 0 |
| 17 | — | 0 | 1 |
| 9 | 2 | 1 | -2 |
| 8 | 1 | -1 | 3 |
| 1 | 1 | 2 | -5 |
| 0 | 8 | -17 | 43 |

Return the preceding row: (1,2,-5).

### Correctness and termination
The initial rows satisfy the invariant. If two consecutive rows satisfy it, subtracting q times the current row from the previous row gives

$$r_{new}=a(x_{prev}-qx_{cur})+b(y_{prev}-qy_{cur}).$$

Hence the invariant is preserved. The Euclidean GCD property preserves the common divisors. Python's divmod ensures the absolute remainder is smaller than the absolute nonzero divisor, including negative divisors. Therefore the algorithm terminates. The final nonzero remainder has absolute value gcd(a,b). If it is negative, negate it and both coefficients. This constructively proves Bézout's identity. For (0,0), our API explicitly returns (0,0,0).

### Implementation
```python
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
```

## 5. Efficient modular inverse
```python
from cryptography_lab.foundations.number_theory import gcd_extended_euclidean


def modular_inverse_euclidean(a: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")
    gcd, x, _ = gcd_extended_euclidean(a, modulus)
    if gcd != 1:
        raise ValueError("Multiplicative inverse does not exist")
    return x % modulus
```
Reducing a before the call is optional: gcd(a,m)=gcd(a mod m,m), and the inverse is unchanged. The unused coefficient is conventionally assigned to `_`.

## 6. Computational complexity
For a positive second operand m of n bits, Euclid takes at most 2n−1 iterations: every two steps reduce the second operand by at least half. Consecutive Fibonacci numbers establish a linear worst-case iteration count. Extended Euclid adds two multiplications and two subtractions per iteration without changing the remainder sequence.

| Algorithm | Worst-case iterations | Auxiliary integer variables |
|---|---|---|
| Brute-force inverse | Θ(m) = Θ(2^n) | Θ(1) |
| Extended Euclidean inverse | Θ(log m) = Θ(n) | Θ(1) |

For 256-bit moduli, the Euclidean bound is 511 iterations versus a brute-force worst-case order of 2^256. These are unit-cost arithmetic comparisons, not total bit-operation costs. Stored integer values require O(N) bits, where N is the maximum input bit length, excluding arithmetic scratch space. With signed inputs, the absolute remainder decreases; the same linear worst-case order holds.

## 7. Cryptographic relevance
RSA educational example: p=61, q=53, N=3233, φ(N)=3120, e=17. Since gcd(e,φ(N))=1, the inverse is d=2753. The public key is (N,e) and the mathematical private key is (N,d). Real RSA can use λ(N) instead of φ(N). Factoring N permits recovery of these parameters; this does not establish that every RSA attack is equivalent to factoring. Modular inverses are also used in affine elliptic-curve arithmetic and inverse number-theoretic transforms.

## 8. Security considerations
These implementations are educational. Python big-integer arithmetic and data-dependent iteration counts are not guaranteed constant-time. Use vetted cryptographic libraries for production.

## 9. Unit testing
- Extended Euclidean algorithm: 19 tests, including signed inputs, zeros, large integers, and the Bézout invariant.
- Efficient modular inverse: 31 tests, including valid and nonexistent inverses, invalid moduli, modulus one, and large integers.
- Total: 50 additional tests; 246 cumulative passing tests as reported by the learner.

## 10. References
- RFC 8017, PKCS #1: https://www.rfc-editor.org/rfc/rfc8017
- RFC 6090, Fundamental Elliptic Curve Cryptography Algorithms: https://www.rfc-editor.org/rfc/rfc6090
- Python built-in functions (`divmod`): https://docs.python.org/3/library/functions.html#divmod
