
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

## 12. Modular Multiplication

### 12.1. Definition

Modular multiplication consists of multiplying two
integers and reducing the result modulo a positive
integer $m$.

$$
a\otimes_m b=(ab)\bmod m
$$

For example:

$$
(3\cdot4)\bmod7=12\bmod7=5
$$

### 12.2. Operand Reduction Property

The operands can be reduced before multiplication
without changing the final result.

$$
(ab)\bmod m=
((a\bmod m)(b\bmod m))\bmod m
$$

#### Mathematical Proof

By Euclidean division:

$$
a=q_1m+r_1
$$

$$
b=q_2m+r_2
$$

Multiplying both expressions:

$$
ab=(q_1m+r_1)(q_2m+r_2)
$$

Applying the distributive property:

$$
ab=q_1q_2m^2+q_1mr_2+q_2mr_1+r_1r_2
$$

Factoring out the modulus:

$$
ab=m(q_1q_2m+q_1r_2+q_2r_1)+r_1r_2
$$

Since the first term is a multiple of the modulus,
it does not affect the remainder.

Therefore:

$$
(ab)\bmod m=(r_1r_2)\bmod m
$$

Substituting the canonical representatives:

$$
(ab)\bmod m=
((a\bmod m)(b\bmod m))\bmod m
$$

### 12.3. Worked Example

Calculate:

$$
(38\cdot53)\bmod7
$$

Method 1: multiply first and reduce afterwards.

$$
2014\bmod7=5
$$

Method 2: reduce the operands first.

$$
38\bmod7=3
$$

$$
53\bmod7=4
$$

$$
(3\cdot4)\bmod7=5
$$

Both methods produce the same result.

### 12.4. Intermediate Result Bounds

When both operands are already reduced:

$$
0\leq a,b\leq m-1
$$

The minimum possible product is:

$$
0\cdot(m-1)=0
$$

The maximum possible product is:

$$
(m-1)^2=m^2-2m+1
$$

Therefore:

$$
0\leq ab\leq(m-1)^2
$$

Unlike modular addition, a single conditional
subtraction is not generally sufficient.

For example, when $m=7$:

$$
6\cdot6=36
$$

$$
36-7=29
$$

The result is still outside the canonical interval.

### 12.5. Reduction by Repeated Subtraction

A possible reduction algorithm consists of repeatedly
subtracting the modulus until the result is smaller
than the modulus.

```python
while product >= modulus:
    product -= modulus
```

For example:

$$
36\rightarrow29\rightarrow22\rightarrow15
\rightarrow8\rightarrow1
$$

Although mathematically correct, this approach
is computationally inefficient for large moduli.

### 12.6. Computational Complexity

The maximum number of iterations is:

$$
T(m)=\left\lfloor\frac{(m-1)^2}{m}\right\rfloor
$$

Expanding the expression:

$$
T(m)=\left\lfloor m-2+\frac{1}{m}\right\rfloor
$$

For $m\geq2$:

$$
T(m)=m-2
$$

For $m=1$, no iterations are required.

Assuming constant-cost subtraction and comparison,
the worst-case time complexity with respect to the
numerical value of the modulus is:

$$
T(m)\in\Theta(m)
$$

However, the number of bits required to represent
a positive integer is:

$$
n=\lfloor\log_2m\rfloor+1
$$

The largest modulus representable with $n$ bits is:

$$
m=2^n-1
$$

Substituting this value:

$$
T(n)=2^n-3
$$

Therefore, for $n\geq2$, the worst-case complexity
with respect to the input size in bits is:

$$
T(n)\in\Theta(2^n)
$$

The algorithm is linear with respect to the numerical
value of the modulus but exponential with respect to
its bit length.

| Modulus bit length | Maximum iterations |
|---:|---:|
| 8 | 253 |
| 16 | 65,533 |
| 32 | 4,294,967,293 |
| 64 | Approximately $1.84\cdot10^{19}$ |
| 128 | Approximately $3.40\cdot10^{38}$ |
| 256 | Approximately $1.16\cdot10^{77}$ |

#### Exponential Growth

Increasing the modulus size by $k$ bits increases
the maximum number of iterations approximately
by a factor of:

$$
\frac{2^{n+k}}{2^n}=2^k
$$

| Additional bits | Approximate growth factor |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 8 | 256 |
| 10 | 1,024 |
| 16 | 65,536 |
| 20 | 1,048,576 |

This makes repeated subtraction unsuitable for
cryptographic arithmetic involving large integers.

The analysis assumes constant-cost arithmetic
operations. A full bit-complexity analysis must
also account for the cost of operating on
arbitrary-precision integers.

### 12.7. Reduction Using Integer Division

By Euclidean division:

$$
p=qm+r
$$

Solving for the remainder:

$$
r=p-qm
$$

The quotient is:

$$
q=\left\lfloor\frac{p}{m}\right\rfloor
$$

Therefore:

$$
p\bmod m=
p-m\left\lfloor\frac{p}{m}\right\rfloor
$$

This avoids repeated subtraction by calculating
the quotient directly.

#### Worked Example

Calculate:

$$
(18\cdot25)\bmod11
$$

Reduce the operands:

$$
18\bmod11=7
$$

$$
25\bmod11=3
$$

Calculate the product:

$$
p=7\cdot3=21
$$

Calculate the quotient:

$$
q=\left\lfloor\frac{21}{11}\right\rfloor=1
$$

Calculate the remainder:

$$
r=21-1\cdot11=10
$$

Therefore:

$$
(18\cdot25)\bmod11=10
$$

### 12.8. Python Implementation

```python
def modular_multiply(a: int, b: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    a_reduced = a % modulus
    b_reduced = b % modulus
    prod_reduced = a_reduced * b_reduced

    quotient = prod_reduced // modulus
    remainder = prod_reduced - quotient * modulus

    return remainder
```

Implementation:

`src/cryptography_lab/foundations/modular_arithmetic.py`

Unit tests:

`tests/foundations/test_modular_arithmetic.py`

### 12.9. Comparison of Modular Operations

| Property | Addition | Subtraction | Multiplication |
|---|---|---|---|
| Minimum intermediate result | $0$ | $-(m-1)$ | $0$ |
| Maximum intermediate result | $2m-2$ | $m-1$ | $(m-1)^2$ |
| Single conditional correction sufficient | Yes | Yes | Not generally |
| Intermediate growth | Linear | Linear | Quadratic |

### 12.10. Cryptographic Relevance

Modular multiplication is a fundamental operation
in many cryptographic algorithms, including:

- RSA.
- Diffie-Hellman key exchange.
- Elliptic curve cryptography.
- Modular exponentiation.
- Finite field arithmetic.
- Modular polynomial arithmetic.
- ML-KEM.
- ML-DSA.

Efficient modular multiplication and reduction
are essential for cryptographic performance.

### 12.11. Security and Performance Considerations

This implementation is intended for educational
purposes.

Replacing the modulo operator with integer division,
multiplication and subtraction is not necessarily
more efficient than Python's native modulo operation.

Production cryptographic implementations may use
specialized reduction techniques, such as Montgomery
reduction or Barrett reduction.

Python's arbitrary-precision integer operations
are not guaranteed to execute in constant time.

Production implementations must consider timing
attacks and other side-channel vulnerabilities.

## 13. Algebraic Properties of Modular Arithmetic

Algebraic properties describe how mathematical
operations behave within a given set.

These properties are fundamental to the study
of algebraic structures such as groups, rings,
and fields.

### 13.1. Closure

#### Definition

A set $S$ is closed under a binary operation
$\star$ if applying the operation to any two
elements of the set always produces another
element belonging to the same set.

$$
\forall a,b\in S,\quad a\star b\in S
$$

#### Ordinary Arithmetic

Consider the set:

$$
S=\{0,1,2,3\}
$$

Ordinary addition is not closed over this set.

For example:

$$
2+3=5\notin S
$$

A single counterexample is sufficient to
disprove the closure property.

#### Modular Arithmetic

Consider the set of canonical representatives:

$$
\mathbb{Z}_m=\{0,1,\ldots,m-1\}
$$

For every positive integer $m$, Euclidean
division guarantees that:

$$
0\leq x\bmod m<m
$$

Therefore, for every pair of elements:

$$
a,b\in\mathbb{Z}_m
$$

Modular addition satisfies:

$$
(a+b)\bmod m\in\mathbb{Z}_m
$$

Modular subtraction satisfies:

$$
(a-b)\bmod m\in\mathbb{Z}_m
$$

Modular multiplication satisfies:

$$
(ab)\bmod m\in\mathbb{Z}_m
$$

Consequently, modular addition, subtraction,
and multiplication satisfy the closure property
for every positive modulus.

This property holds regardless of whether
the modulus is prime or composite.

#### Comparison with Ordinary Arithmetic

| Operation | Ordinary arithmetic | Modular arithmetic |
|---|---|---|
| Addition | Not closed for $m\geq2$ | Closed |
| Subtraction | Not closed for $m\geq2$ | Closed |
| Multiplication | Not closed for $m\geq3$ | Closed |

For $m=1$, all three ordinary operations
are closed because the set contains only zero.

For $m=2$, ordinary multiplication is also closed.

#### Python Implementation

The following function exhaustively verifies
the closure property for all possible pairs
of canonical representatives.

```python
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
```

The function uses an early return whenever
a closure violation is detected.

Exhaustive verification for a particular modulus
does not replace the general mathematical proof.

#### Temporal Complexity

The outer loop performs $m$ iterations.

The inner loop performs $m$ iterations for
each iteration of the outer loop.

Each pair requires three modular operations
when all closure checks succeed.

Therefore, the total number of modular
operation calls is:

$$
T(m)=3m^2
$$

Assuming constant-cost arithmetic operations,
the worst-case time complexity is:

$$
T(m)\in\Theta(m^2)
$$

The algorithm exhibits quadratic growth with
respect to the numerical value of the modulus.

#### Complexity with Respect to Input Bit Length

Let $n$ represent the bit length of the modulus.

$$
n=\lfloor\log_2m\rfloor+1
$$

The largest modulus representable with $n$ bits is:

$$
m=2^n-1
$$

Substituting into the operation count:

$$
T(n)=3(2^n-1)^2
$$

Expanding the expression:

$$
T(n)=3(2^{2n}-2^{n+1}+1)
$$

The dominant term is:

$$
2^{2n}=4^n
$$

Therefore, under the constant-cost arithmetic
model:

$$
T(n)\in\Theta(4^n)
$$

The algorithm exhibits exponential growth
with respect to the input bit length.

#### Exponential Growth Factor

Increasing the modulus bit length by $k$ bits
increases the dominant operation count by:

$$
\frac{4^{n+k}}{4^n}=4^k
$$

| Additional bits | Approximate growth factor |
|---:|---:|
| 1 | 4 |
| 2 | 16 |
| 4 | 256 |
| 8 | 65,536 |
| 10 | 1,048,576 |
| 16 | 4,294,967,296 |

#### Auxiliary Space Complexity

Python's range objects do not materialize
all their elements in memory.

The algorithm maintains only a constant
number of integer variables, iterators,
and temporary arithmetic results.

It does not store previously verified pairs.

Under the constant-size integer model:

$$
S(m)\in\Theta(1)
$$

If all pairs were explicitly stored in a list,
the auxiliary space complexity would instead be:

$$
S(m)\in\Theta(m^2)
$$

Python integers use arbitrary-precision arithmetic.

When measuring memory in bits, the auxiliary
space required by the implementation grows
linearly with the modulus bit length:

$$
S(n)\in\Theta(n)
$$

#### Complexity Summary

| Metric | Complexity |
|---|---|
| Time relative to modulus value | $\Theta(m^2)$ |
| Time relative to input bit length | $\Theta(4^n)$ |
| Auxiliary space with constant-size integers | $\Theta(1)$ |
| Auxiliary space measured in bits | $\Theta(n)$ |

The time complexity assumes constant-cost
arithmetic operations. A complete bit-complexity
analysis must also account for the computational
cost of arbitrary-precision arithmetic.

#### Cryptographic Relevance

Closure guarantees that repeated modular
operations produce results within the
same mathematical domain.

This property is fundamental to:

- Finite field arithmetic.
- Modular exponentiation.
- Elliptic curve arithmetic.
- Polynomial quotient rings.
- Lattice-based cryptography.
- ML-KEM and ML-DSA.

#### Limitations

Exhaustive closure verification is intended
for educational purposes and small moduli.

Its exponential growth with respect to the
input bit length makes it impractical for
large cryptographic moduli.

Mathematical proofs establish closure without
requiring exhaustive enumeration.
