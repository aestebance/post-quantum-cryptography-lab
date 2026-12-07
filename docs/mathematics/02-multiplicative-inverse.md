# Modular Multiplicative Inverse

## 1. Introduction

The multiplicative inverse of an integer $a$ modulo $m$ is an integer $b$ satisfying:

$$
ab \equiv 1 \pmod m
$$

It is commonly denoted as:

$$
a^{-1} \pmod m
$$

Unlike ordinary arithmetic, a modular multiplicative inverse does not always exist.

For example:

$$
3 \cdot 5 \equiv 1 \pmod 7
$$

Therefore:

$$
3^{-1} \equiv 5 \pmod 7
$$

## 2. Existence of Multiplicative Inverses

A modular multiplicative inverse exists if and only if the integer and the modulus are coprime:

$$
a^{-1} \text{ exists} \iff \gcd(a,m)=1
$$

### 2.1. Necessary Condition

Assume that a multiplicative inverse exists:

$$
ab \equiv 1 \pmod m
$$

By the definition of modular congruence:

$$
ab-mk=1
$$

Suppose that $a$ and $m$ share a common divisor $d>1$:

$$
a=dx,\qquad m=dy
$$

Substituting:

$$
dxb-dyk=1
$$

Factoring out $d$:

$$
d(xb-yk)=1
$$

This is impossible because no integer multiple of $d>1$ can equal 1.

Therefore:

$$
a^{-1} \text{ exists} \implies \gcd(a,m)=1
$$

The sufficient condition will be formally demonstrated using Bézout's identity in a subsequent unit.

### 2.2. Prime and Composite Moduli

For a prime modulus $p$, every nonzero canonical representative is coprime with $p$ and therefore has a multiplicative inverse.

For a composite modulus $m$, only elements coprime with $m$ have multiplicative inverses.

| Integer | Modulus | GCD | Inverse |
|---:|---:|---:|---:|
| 3 | 7 | 1 | 5 |
| 4 | 7 | 1 | 2 |
| 2 | 8 | 2 | Does not exist |
| 3 | 8 | 1 | 3 |
| 6 | 15 | 3 | Does not exist |
| 0 | 7 | 7 | Does not exist |

## 3. Zero Divisors

A zero divisor is a nonzero element $a$ for which another nonzero element $b$ exists such that:

$$
ab \equiv 0 \pmod m
$$

For example:

$$
2 \cdot 4 \equiv 0 \pmod 8
$$

Both 2 and 4 are zero divisors modulo 8.

### 3.1. Prime Moduli

Prime moduli have no zero divisors.

According to Euclid's lemma, if a prime $p$ divides a product, it must divide at least one of its factors:

$$
p \mid ab \implies p \mid a \lor p \mid b
$$

Since nonzero canonical representatives are strictly smaller than $p$, neither factor can be divisible by $p$.

### 3.2. Composite Moduli

Every composite modulus can be expressed as:

$$
m=xy
$$

Where:

$$
1<x<m,\qquad 1<y<m
$$

Consequently:

$$
xy \equiv 0 \pmod m
$$

Both factors are nonzero canonical representatives and therefore zero divisors.

### 3.3. Relationship with Multiplicative Inverses

Assume that a zero divisor $a$ has a multiplicative inverse:

$$
ab \equiv 0 \pmod m
$$

Multiplying both sides by its inverse:

$$
a^{-1}(ab)\equiv0\pmod m
$$

By associativity:

$$
(a^{-1}a)b\equiv0\pmod m
$$

Therefore:

$$
b\equiv0\pmod m
$$

This contradicts the assumption that $b$ is a nonzero canonical representative.

Consequently, zero divisors cannot have multiplicative inverses.

### 3.4. Comparison

The following properties apply to moduli greater than or equal to 2.

| Property | Prime modulus | Composite modulus |
|---|---|---|
| All nonzero elements are invertible | Yes | No |
| Zero divisors exist | No | Yes |
| All coprime elements are invertible | Yes | Yes |

## 4. Uniqueness of Multiplicative Inverses

Assume that $b$ and $c$ are multiplicative inverses of $a$:

$$
ab\equiv1\pmod m
$$

$$
ac\equiv1\pmod m
$$

Therefore:

$$
ab\equiv ac\pmod m
$$

Multiplying both sides by $b$:

$$
bab\equiv bac\pmod m
$$

Applying associativity:

$$
(ba)b\equiv(ba)c\pmod m
$$

Since $ba\equiv1\pmod m$:

$$
b\equiv c\pmod m
$$

If both elements are canonical representatives:

$$
b=c
$$

Thus, the modular multiplicative inverse is unique whenever it exists.

## 5. Brute-Force Algorithm

A modular multiplicative inverse can be computed by examining every canonical representative until the multiplicative identity is obtained.

The algorithm performs the following steps:

1. Validate that the modulus is positive.
2. Reduce the input to its canonical representative.
3. Compute the canonical multiplicative identity.
4. Iterate over all canonical representatives.
5. Return the first candidate satisfying the inverse condition.
6. Raise an exception if no inverse exists.

### 5.1. Python Implementation

```python
def modular_inverse_brute_force(a: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    canonical = a % modulus
    identity = 1 % modulus

    for x in range(modulus):
        if modular_multiply(canonical, x, modulus) == identity:
            return x

    raise ValueError("Multiplicative inverse does not exist")
```

### 5.2. Special Case: Modulus One

For modulus 1, the set of canonical representatives contains only zero:

$$
\mathbb Z_1=\{0\}
$$

The additive and multiplicative identities coincide:

$$
0\equiv1\pmod1
$$

Under this convention, the multiplicative inverse is zero.

The implementation supports this special case by computing the multiplicative identity as `1 % modulus` and including zero among the candidates.

### 5.3. Loop-Invariant Code Motion

The multiplicative identity remains constant throughout the loop.

Computing it before the loop avoids unnecessary repeated modulo operations.

This optimization is known as Loop-Invariant Code Motion (LICM).

## 6. Computational Complexity

### 6.1. Time Complexity

In the best case, the algorithm finds the inverse during the first iteration.

In the worst case, it examines all $m$ canonical representatives.

Under the unit-cost arithmetic model:

| Case | Complexity |
|---|---|
| Best case | $\Theta(1)$ |
| Worst case | $\Theta(m)$ |

### 6.2. Input Bit-Length Complexity

Let $n$ represent the bit length of the modulus:

$$
n=\lfloor\log_2m\rfloor+1
$$

Therefore:

$$
2^{n-1}\leq m<2^n
$$

The worst-case iteration complexity becomes:

$$
T(n)=\Theta(2^n)
$$

Although the algorithm is linear with respect to the numerical value of the modulus, it is exponential with respect to its binary representation length.

Increasing the modulus bit length by $k$ increases the approximate maximum number of iterations by:

$$
2^k
$$

For example:

$$
\frac{2^{512}}{2^{256}}=2^{256}
$$

This analysis counts iterations under a unit-cost arithmetic model. Actual arithmetic operations on arbitrary-precision integers introduce additional computational costs.

### 6.3. Auxiliary Space Complexity

The algorithm maintains a constant number of variables and does not allocate collections proportional to the modulus.

Under the unit-cost model:

$$
S(m)=\Theta(1)
$$

When accounting for the binary representation of the auxiliary integer variables:

$$
S(n)=\Theta(n)
$$

This excludes the internal workspace required by arbitrary-precision arithmetic operations.

## 7. Cryptographic Relevance

Multiplicative inverses are fundamental to several cryptographic constructions.

### 7.1. RSA

The RSA private exponent is computed as a modular multiplicative inverse of the public exponent:

$$
ed\equiv1\pmod{\lambda(N)}
$$

A common textbook construction uses Euler's totient function instead:

$$
ed\equiv1\pmod{\varphi(N)}
$$

### 7.2. Elliptic Curve Cryptography

Modular multiplicative inverses enable division in finite fields.

They are required in affine-coordinate elliptic curve point addition and point doubling.

### 7.3. Post-Quantum Cryptography

Modular arithmetic and multiplicative inverses are relevant to polynomial arithmetic and the Number Theoretic Transform (NTT), which are used in lattice-based cryptographic algorithms such as ML-KEM and ML-DSA.

## 8. Security and Performance Considerations

The brute-force algorithm is unsuitable for production cryptography because:

- Its worst-case iteration complexity is exponential in the modulus bit length.
- Its execution time depends on the position of the inverse.
- It does not provide constant-time execution guarantees.
- Python arbitrary-precision arithmetic is not designed to guarantee resistance to timing side-channel attacks.

More efficient approaches, including the Extended Euclidean Algorithm, will be introduced in subsequent units.

## 9. Unit Testing

The implementation is validated through 25 additional unit tests.

The tests cover:

- Prime and composite moduli.
- Existing multiplicative inverses.
- Nonexistent multiplicative inverses.
- Negative integers.
- Canonical representatives.
- Modulus one.
- Invalid moduli.
- Multiplicative identity verification.
- Exception handling.

| Test category | Tests |
|---|---:|
| Existing inverses | 14 |
| Nonexistent inverses | 8 |
| Invalid moduli | 3 |
| Total new tests | 25 |
| Cumulative passing tests | 156 |

## 10. References

- [FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://doi.org/10.6028/NIST.FIPS.203)
- [FIPS 204 — Module-Lattice-Based Digital Signature Standard](https://doi.org/10.6028/NIST.FIPS.204)
- [RFC 8017 — PKCS #1: RSA Cryptography Specifications Version 2.2](https://www.rfc-editor.org/rfc/rfc8017)
- [RFC 6090 — Fundamental Elliptic Curve Cryptography Algorithms](https://www.rfc-editor.org/rfc/rfc6090)