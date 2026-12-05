
# 01 - Modular Arithmetic

## 1. Introduction

Modular arithmetic is a system of arithmetic in which
integers wrap around after reaching a fixed value called
the modulus.

It is a fundamental mathematical building block of
classical and post-quantum cryptography.

### Learning Objectives

- Understand Euclidean division.
- Understand the modulo operation.
- Calculate remainders for positive and negative integers.
- Understand Python's integer division and modulo operators.
- Implement basic modular arithmetic operations.

## 2. Euclidean Division

For every integer $a$ and positive integer $m$, there
exist unique integers $q$ and $r$ such that:

$$
a = qm + r
$$

subject to:

$$
0 \leq r < m
$$

Where:

| Symbol | Description |
|--------|-------------|
| $a$ | Dividend |
| $m$ | Modulus |
| $q$ | Quotient |
| $r$ | Remainder |

### Example

$$
17 = 3 \cdot 5 + 2
$$

The quotient is 3 and the remainder is 2.

## 3. The Modulo Operation

The modulo operation returns the remainder of
Euclidean division.

$$
a \bmod m = r
$$

It can also be expressed as:

$$
a \bmod m =
a - m \left\lfloor \frac{a}{m} \right\rfloor
$$

The floor function returns the greatest integer
less than or equal to its argument.

### Examples

| Expression | Result |
|------------|--------|
| $17 \bmod 5$ | 2 |
| $22 \bmod 5$ | 2 |
| $27 \bmod 5$ | 2 |
| $30 \bmod 5$ | 0 |
| $31 \bmod 5$ | 1 |

## 4. Negative Integers

The Euclidean remainder is always non-negative
when the modulus is positive.

For example:

$$
-3 \bmod 5 =
-3 - 5\left\lfloor\frac{-3}{5}\right\rfloor
$$

Since:

$$
\left\lfloor -0.6 \right\rfloor = -1
$$

We obtain:

$$
-3 \bmod 5 = -3 + 5 = 2
$$

## 5. Python Implementation

Python provides integer floor division and modulo
operators:

```python
a = 17
m = 5

quotient = a // m
remainder = a % m

assert quotient == 3
assert remainder == 2
```

The built-in divmod function returns both values:

```python
quotient, remainder = divmod(17, 5)
```

Python also handles negative integers consistently
with Euclidean division when the modulus is positive:

```python
assert -3 % 5 == 2
assert -8 % 5 == 2
assert -13 % 5 == 2
```

### Cross-language Considerations

Not all programming languages implement the remainder
operator using the same convention.

For example, Java's remainder operator may return a
negative result, whereas Math.floorMod returns a
non-negative result for positive moduli.

This difference must be considered when porting
cryptographic implementations between languages.

## 6. Cryptographic Applications

Modular arithmetic is used extensively in:

- RSA.
- Diffie-Hellman key exchange.
- Elliptic curve cryptography.
- Lattice-based cryptography.
- ML-KEM.
- ML-DSA.

Examples of cryptographic moduli:

| Algorithm | Modulus |
|-----------|---------|
| RSA | $n = pq$ |
| secp256k1 | $2^{256} - 2^{32} - 977$ |
| ML-KEM | $3329$ |
| ML-DSA | $8380417$ |

Modular arithmetic alone does not provide
cryptographic security. Security depends on the
underlying computational problems and the design
of the cryptographic scheme.

## 7. References

- NIST-002: FIPS 203, ML-KEM.
- NIST-003: FIPS 204, ML-DSA.
- Python Language Reference:
  https://docs.python.org/3/reference/expressions.html

## 8. Modular Congruence

Two integers are congruent modulo a positive integer
$m$ if they have the same remainder when divided by $m$.

### 8.1. Mathematical Notation

$$
a \equiv b \pmod{m}
$$

This notation means that $a$ is congruent to $b$
modulo $m$.

Congruence does not imply ordinary equality.

For example:

$$
17 \neq 22
$$

However:

$$
17 \equiv 22 \pmod{5}
$$

### 8.2. Formal Definition

Two integers are congruent modulo $m$ if and only
if their difference is divisible by $m$.

$$
a \equiv b \pmod{m}
\iff m \mid (a-b)
$$

Equivalently:

$$
a-b=km,\qquad k\in\mathbb{Z}
$$

The following statements are equivalent:

$$
a \equiv b \pmod{m}
$$

$$
a \bmod m = b \bmod m
$$

$$
(a-b)\bmod m=0
$$

### 8.3. Mathematical Proof

Assume that two integers have the same remainder
$r$ under Euclidean division:

$$
a=q_1m+r
$$

$$
b=q_2m+r
$$

Subtracting both expressions gives:

$$
a-b=q_1m+r-q_2m-r
$$

Simplifying:

$$
a-b=m(q_1-q_2)
$$

Therefore, their difference is an integer multiple
of the modulus.

Conversely, if their difference is a multiple of
the modulus, both integers have the same remainder.

### 8.4. Worked Examples

| a | b | Modulus | Congruent |
|---|---|---------|-----------|
| 17 | 22 | 5 | True |
| 17 | 27 | 5 | True |
| 17 | 22 | 7 | False |
| -3 | 7 | 5 | True |
| -3 | -8 | 5 | True |
| 100 | 200 | 1 | True |

### 8.5. Programming Exercise

Implement the following function:

```python
def is_congruent(a: int, b: int, modulus: int) -> bool:
    pass
```

Requirements:

- Accept positive and negative integers.
- Require a strictly positive modulus.
- Raise ValueError for an invalid modulus.
- Return a boolean indicating whether both integers
  are congruent.
- Do not use external dependencies.

Implementation location:

`src/cryptography_lab/foundations/modular_arithmetic.py`


