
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

## 9. Equivalence Classes

An equivalence class modulo $m$ is the set of all
integers that are congruent to a given integer $a$.

### 9.1. Formal Definition

$$
[a]_m = \{a + km \mid k \in \mathbb{Z}\}
$$

For example, the equivalence class of 2 modulo 5 is:

$$
[2]_5 = \{\ldots,-8,-3,2,7,12,17,\ldots\}
$$

Every element in this class has the same remainder
when divided by 5.

### 9.2. Canonical Representatives

Each equivalence class contains infinitely many
integers.

For a positive modulus $m$, its canonical
representative is the unique integer $r$ satisfying:

$$
0 \leq r < m
$$

For example:

$$
[17]_5 = [22]_5 = [-3]_5 = [2]_5
$$

The canonical representative is 2.

Python's modulo operator returns the canonical
representative when the modulus is positive.

### 9.3. The Set of Residue Classes

The set of all equivalence classes modulo $m$
is denoted by:

$$
\mathbb{Z}/m\mathbb{Z}
$$

It is also commonly written as $\mathbb{Z}_m$.

Using canonical representatives:

$$
\mathbb{Z}_m = \{0,1,\ldots,m-1\}
$$

This set contains exactly $m$ distinct elements
when identified with its canonical representatives.

### 9.4. Cryptographic Relevance

Modular arithmetic partitions the infinite set
of integers into a finite number of equivalence
classes.

These classes provide the foundation for modular
algebraic structures used in classical and
post-quantum cryptography.

## 10. Modular Addition

### 10.1. Definition

Modular addition consists of adding two integers
and reducing the result modulo a positive integer $m$.

$$
a \oplus_m b = (a+b)\bmod m
$$

For example:

$$
(5+4)\bmod 7 = 9\bmod 7 = 2
$$

The result always belongs to the set of canonical
representatives:

$$
\mathbb{Z}_m = \{0,1,\ldots,m-1\}
$$

### 10.2. Operand Reduction Property

The operands can be reduced before performing
the addition without changing the final result.

$$
(a+b)\bmod m =
((a\bmod m)+(b\bmod m))\bmod m
$$

#### Mathematical Proof

By Euclidean division:

$$
a=q_1m+r_1
$$

$$
b=q_2m+r_2
$$

Adding both expressions:

$$
a+b=m(q_1+q_2)+(r_1+r_2)
$$

Since the first term is a multiple of the modulus,
it does not affect the remainder.

Therefore:

$$
(a+b)\bmod m=(r_1+r_2)\bmod m
$$

Substituting the canonical representatives:

$$
(a+b)\bmod m =
((a\bmod m)+(b\bmod m))\bmod m
$$

### 10.3. Worked Example

Calculate:

$$
(38+53)\bmod 7
$$

Method 1: add first and reduce afterwards.

$$
91\bmod 7=0
$$

Method 2: reduce the operands first.

$$
38\bmod 7=3
$$

$$
53\bmod 7=4
$$

$$
(3+4)\bmod 7=0
$$

Both methods produce the same result.

### 10.4. Conditional Subtraction

When both operands are already reduced:

$$
0\leq a,b\leq m-1
$$

Their sum satisfies:

$$
0\leq a+b\leq 2m-2
$$

Let:

$$
s=a+b
$$

If $s<m$, the result is already a canonical
representative.

Otherwise, subtracting the modulus once is sufficient:

$$
0\leq s-m\leq m-2
$$

Therefore, modular addition can be implemented as:

$$
a\oplus_m b=
\begin{cases}
s & \text{if } s<m\\
s-m & \text{if } s\geq m
\end{cases}
$$

For the special case $m=1$, both reduced operands
are zero and conditional subtraction is never required.

### 10.5. Python Implementation

```python
def modular_add(a: int, b: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    a_reduced = a % modulus
    b_reduced = b % modulus
    sum_reduced = a_reduced + b_reduced

    if sum_reduced >= modulus:
        sum_reduced -= modulus

    return sum_reduced
```

Implementation:

`src/cryptography_lab/foundations/modular_arithmetic.py`

Unit tests:

`tests/foundations/test_modular_arithmetic.py`

### 10.6. Cryptographic Relevance

Reducing operands before performing arithmetic
operations prevents intermediate values from
growing unnecessarily.

Conditional subtraction is a common technique
in modular arithmetic implementations, particularly
when operands are already reduced.

Modular addition is used in:

- Elliptic curve arithmetic.
- Modular exponentiation algorithms.
- Finite field arithmetic.
- Polynomial arithmetic.
- Lattice-based cryptography.
- ML-KEM and ML-DSA.

### 10.7. Security Considerations

The implementation is intended for educational
purposes.

Conditional branches and Python's arbitrary-precision
integer operations are not guaranteed to execute
in constant time.

Production cryptographic implementations must
consider timing attacks and other side-channel
vulnerabilities.

## 11. Modular Subtraction

### 11.1. Definition

Modular subtraction consists of subtracting two integers
and reducing the result modulo a positive integer $m$.

$$
a \ominus_m b = (a-b)\bmod m
$$

Unlike ordinary subtraction, modular subtraction always
returns a non-negative canonical representative.

For example:

$$
(3-5)\bmod 7=-2\bmod 7=5
$$

### 11.2. Operand Reduction Property

The operands can be reduced before performing
the subtraction without changing the final result.

$$
(a-b)\bmod m =
((a\bmod m)-(b\bmod m))\bmod m
$$

#### Mathematical Proof

By Euclidean division:

$$
a=q_1m+r_1
$$

$$
b=q_2m+r_2
$$

Subtracting both expressions:

$$
a-b=q_1m+r_1-q_2m-r_2
$$

Rearranging the terms:

$$
a-b=m(q_1-q_2)+(r_1-r_2)
$$

Since the first term is a multiple of the modulus,
it does not affect the remainder.

Therefore:

$$
(a-b)\bmod m=(r_1-r_2)\bmod m
$$

Substituting the canonical representatives:

$$
(a-b)\bmod m =
((a\bmod m)-(b\bmod m))\bmod m
$$

### 11.3. Worked Example

Calculate:

$$
(24-39)\bmod 7
$$

Method 1: subtract first and reduce afterwards.

$$
-15\bmod 7=6
$$

Method 2: reduce the operands first.

$$
24\bmod 7=3
$$

$$
39\bmod 7=4
$$

$$
(3-4)\bmod 7=-1\bmod 7=6
$$

Both methods produce the same result.

### 11.4. Conditional Addition

When both operands are already reduced:

$$
0\leq a,b\leq m-1
$$

The minimum possible difference is:

$$
0-(m-1)=-(m-1)
$$

The maximum possible difference is:

$$
(m-1)-0=m-1
$$

Therefore:

$$
-(m-1)\leq a-b\leq m-1
$$

Let:

$$
d=a-b
$$

If $d\geq 0$, the result is already a canonical
representative.

If $d<0$, adding the modulus once is sufficient.

For the smallest possible negative difference:

$$
-(m-1)+m=1
$$

For the largest possible negative difference:

$$
-1+m=m-1
$$

Therefore, for a negative difference:

$$
1\leq d+m\leq m-1
$$

Modular subtraction can be implemented as:

$$
a\ominus_m b=
\begin{cases}
d & \text{if } d\geq 0\\
d+m & \text{if } d<0
\end{cases}
$$

For the special case $m=1$, both reduced operands
are zero and conditional addition is never required.

### 11.5. Python Implementation

```python
def modular_subtract(a: int, b: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    a_reduced = a % modulus
    b_reduced = b % modulus
    sub_reduced = a_reduced - b_reduced

    if sub_reduced < 0:
        sub_reduced += modulus

    return sub_reduced
```

Implementation:

`src/cryptography_lab/foundations/modular_arithmetic.py`

Unit tests:

`tests/foundations/test_modular_arithmetic.py`

### 11.6. Comparison with Modular Addition

| Property | Addition | Subtraction |
|---|---|---|
| Minimum intermediate result | $0$ | $-(m-1)$ |
| Maximum intermediate result | $2m-2$ | $m-1$ |
| Correction condition | $s\geq m$ | $d<0$ |
| Correction operation | Subtract $m$ | Add $m$ |
| Maximum corrections | 1 | 1 |

Both algorithms avoid an additional modulo operation
after operating on reduced operands.

### 11.7. Cryptographic Relevance

Modular subtraction is used in:

- Elliptic curve arithmetic.
- Finite field arithmetic.
- Modular polynomial arithmetic.
- Lattice-based cryptography.
- ML-KEM and ML-DSA.

Keeping intermediate values within predictable bounds
is important when implementing cryptographic algorithms
using fixed-width integers.

### 11.8. Security Considerations

This implementation is intended for educational purposes.

Conditional branches and Python's arbitrary-precision
integer operations are not guaranteed to execute
in constant time.

Production cryptographic implementations must consider
timing attacks and other side-channel vulnerabilities.
