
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
### 13.2. Commutativity

#### 13.2.1. Definition

A binary operation $\star$ on a set $S$ is commutative if:

$$
\forall a,b \in S,\quad a \star b = b \star a
$$

The order of the operands does not affect the result.

#### 13.2.2. Modular Addition

Modular addition is commutative for every positive modulus:

$$
(a+b)\bmod m=(b+a)\bmod m
$$

**Proof:**

Since ordinary integer addition is commutative:

$$
a+b=b+a
$$

Applying the modulo operation to both sides preserves equality.

#### 13.2.3. Modular Multiplication

Modular multiplication is commutative for every positive modulus:

$$
(ab)\bmod m=(ba)\bmod m
$$

**Proof:**

Since ordinary integer multiplication is commutative:

$$
ab=ba
$$

Applying the modulo operation to both sides preserves equality.

#### 13.2.4. Modular Subtraction

Modular subtraction is not generally commutative.

For example, with $m=7$:

$$
(2-5)\bmod 7=4
$$

$$
(5-2)\bmod 7=3
$$

However, modular subtraction is commutative for certain moduli.

Starting from the commutativity condition:

$$
a-b\equiv b-a\pmod m
$$

Rearranging:

$$
2(a-b)\equiv 0\pmod m
$$

For $m\geq 2$, choosing $a=1$ and $b=0$ gives:

$$
2\equiv 0\pmod m
$$

Therefore, $m$ must divide 2.

The only positive divisors of 2 are 1 and 2.

For $m=1$, the set contains only the canonical representative 0,
so commutativity holds trivially.

For $m=2$, the expression $2(a-b)$ is always divisible by 2.

Consequently, modular subtraction is commutative over the entire
set if and only if:

$$
m\in\{1,2\}
$$

#### 13.2.5. Summary of Commutative Operations

| Operation | Commutative |
|---|---|
| Modular addition | For every positive modulus |
| Modular multiplication | For every positive modulus |
| Modular subtraction | Only for modulus 1 and 2 |

#### 13.2.6. Exhaustive Verification

Commutativity can be verified computationally by comparing
the results of an operation with its operands reversed.

The original implementation examined every ordered pair:

$$
(a,b)\in\mathbb{Z}_m\times\mathbb{Z}_m
$$

For each pair, four modular function calls were performed:

- Modular addition with operands $(a,b)$.
- Modular addition with operands $(b,a)$.
- Modular multiplication with operands $(a,b)$.
- Modular multiplication with operands $(b,a)$.

The total number of pairs was:

$$
P(m)=m^2
$$

The exact number of modular function calls, assuming all
comparisons succeed, was:

$$
T(m)=4m^2
$$

#### 13.2.7. Optimization Through Symmetry

The original algorithm performed redundant comparisons.

Checking the pair $(a,b)$ already establishes the same
equality as checking $(b,a)$.

Additionally, diagonal pairs where $a=b$ do not need
to be checked because deterministic operations produce
identical results for identical inputs.

Therefore, only pairs satisfying the following condition
need to be examined:

$$
0\leq a<b<m
$$

The optimized implementation is:

```python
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
```

#### 13.2.8. Number of Iterations

The optimized algorithm examines:

$$
P(m)=(m-1)+(m-2)+\cdots+1
$$

Using the arithmetic series formula:

$$
P(m)=\frac{m(m-1)}{2}
$$

This is equivalent to choosing two distinct elements
from a set of $m$ elements without considering their order:

$$
\binom{m}{2}=\frac{m(m-1)}{2}
$$

Since each pair requires four modular function calls:

$$
T(m)=4\frac{m(m-1)}{2}
$$

Simplifying:

$$
T(m)=2m^2-2m
$$

The relative reduction in modular function calls is:

$$
R(m)=1-\frac{2m^2-2m}{4m^2}
$$

$$
R(m)=\frac{1}{2}+\frac{1}{2m}
$$

As the modulus increases, the reduction approaches 50%:

$$
\lim_{m\to\infty}R(m)=\frac{1}{2}
$$

#### 13.2.9. Time Complexity

Under the unit-cost arithmetic model, the original
implementation has time complexity:

$$
\Theta(m^2)
$$

The optimized implementation has time complexity:

$$
\Theta(2m^2-2m)=\Theta(m^2)
$$

Although the optimization reduces the number of operations,
it does not change the asymptotic growth rate.

This illustrates the distinction between performance
optimization and asymptotic complexity improvement.

#### 13.2.10. Complexity with Respect to Input Bit Length

Let $n$ be the number of bits required to represent
the positive modulus $m$.

Then:

$$
2^{n-1}\leq m\leq 2^n-1
$$

For the largest modulus representable with $n$ bits,
the original number of modular function calls is:

$$
T(n)=4(2^n-1)^2
$$

Expanding:

$$
T(n)=4\cdot2^{2n}-8\cdot2^n+4
$$

The dominant term is proportional to:

$$
2^{2n}=4^n
$$

Therefore, under the unit-cost arithmetic model:

$$
\Theta(4^n)
$$

The optimized implementation retains the same
asymptotic complexity.

Both algorithms are exponential with respect to the
binary representation length of the modulus.

#### 13.2.11. Auxiliary Space Complexity

Neither implementation stores all operand pairs or
intermediate results.

Python's `range()` provides a memory-efficient
representation of integer sequences.

Under the assumption that integers occupy a constant
amount of memory, the auxiliary space complexity is:

$$
\Theta(1)
$$

However, Python integers have arbitrary precision.

When memory is measured in bits, the integer values
maintained by the algorithm require space proportional
to the bit length of the modulus.

The unit-cost model also abstracts away the actual
computational cost of arbitrary-precision arithmetic.

#### 13.2.12. Complexity Comparison

| Metric | Original | Optimized |
|---|---|---|
| Operand pairs | $m^2$ | $\frac{m(m-1)}{2}$ |
| Modular function calls | $4m^2$ | $2m^2-2m$ |
| Time complexity | $\Theta(m^2)$ | $\Theta(m^2)$ |
| Complexity in input bits | $\Theta(4^n)$ | $\Theta(4^n)$ |
| Auxiliary space | $\Theta(1)$ | $\Theta(1)$ |

The asymptotic bounds in this table assume unit-cost
arithmetic and successful verification of all pairs.

#### 13.2.13. Cryptographic Relevance

Commutativity is a fundamental algebraic property used
in the mathematical structures underlying cryptography.

Relevant applications include:

- Modular arithmetic in RSA.
- Finite field arithmetic.
- Elliptic curve arithmetic.
- Polynomial arithmetic over finite fields.
- Algebraic structures used in lattice-based cryptography.

Understanding commutativity also helps identify redundant
computations and simplify mathematical expressions.

#### 13.2.14. Limitations and Security Considerations

Exhaustive verification for a particular modulus does
not constitute a general mathematical proof.

The exponential complexity with respect to input bit
length makes exhaustive verification impractical for
cryptographic-sized moduli.

The implementation verifies modular addition and
multiplication only. Modular subtraction is deliberately
excluded because it is not generally commutative.

The implementation is intended for educational purposes
and is not designed to provide constant-time execution.

#### 13.2.15. Unit Testing

The implementation is tested using:

- Prime moduli.
- Composite moduli.
- Modulus 1.
- Modulus 2.
- Invalid moduli.

The optimized implementation preserves the behavior
of the original implementation for the tested inputs.

At this stage, the modular arithmetic test suite
contains 81 passing tests.

The current tests do not exercise the early-return
branches associated with failed commutativity checks.
### 13.3. Associativity

#### 13.3.1. Definition

A binary operation $\star$ on a set $S$ is associative if:

$$
\forall a,b,c\in S,\quad
(a\star b)\star c=a\star(b\star c)
$$

Associativity establishes that the grouping of operands
does not affect the result.

Unlike commutativity, associativity requires three operands.

- Commutativity changes the order of operands.
- Associativity changes the grouping of operands.

#### 13.3.2. Modular Addition

Modular addition is associative for every positive modulus.

Using the operand reduction property:

$$
((a+b)\bmod m+c)\bmod m=(a+b+c)\bmod m
$$

Similarly:

$$
(a+(b+c)\bmod m)\bmod m=(a+b+c)\bmod m
$$

Since both expressions produce the same result, modular
addition is associative.

**Worked example:**

Let $a=5$, $b=6$, $c=4$, and $m=7$.

$$
((5+6)\bmod7+4)\bmod7=1
$$

$$
(5+(6+4)\bmod7)\bmod7=1
$$

#### 13.3.3. Modular Multiplication

Modular multiplication is associative for every
positive modulus.

Using the operand reduction property:

$$
(((ab)\bmod m)c)\bmod m=(abc)\bmod m
$$

Similarly:

$$
(a((bc)\bmod m))\bmod m=(abc)\bmod m
$$

Both expressions produce the same result.

**Worked example:**

$$
(((5\cdot6)\bmod7)\cdot4)\bmod7=1
$$

$$
(5\cdot((6\cdot4)\bmod7))\bmod7=1
$$

#### 13.3.4. Modular Subtraction

Modular subtraction is not generally associative.

Consider the following counterexample:

$$
((5-6)\bmod7-4)\bmod7=2
$$

$$
(5-(6-4)\bmod7)\bmod7=3
$$

Since the results differ, modular subtraction is not
associative for modulus 7.

To determine the moduli for which subtraction is
associative, consider:

$$
(a-b)-c\equiv a-(b-c)\pmod m
$$

Expanding both sides:

$$
a-b-c\equiv a-b+c\pmod m
$$

Simplifying:

$$
-c\equiv c\pmod m
$$

Therefore:

$$
2c\equiv0\pmod m
$$

For $m\geq2$, choosing $c=1$ implies:

$$
2\equiv0\pmod m
$$

Consequently, the modulus must divide 2.

For modulus 1, associativity holds trivially because
the only canonical representative is zero.

For modulus 2, the expression $2c$ is always
divisible by 2.

Therefore, modular subtraction is associative if
and only if:

$$
m\in\{1,2\}
$$

#### 13.3.5. Summary of Algebraic Properties

| Operation | Closure | Commutativity | Associativity |
|---|---|---|---|
| Modular addition | Yes | Yes | Yes |
| Modular subtraction | Yes | Only $m=1,2$ | Only $m=1,2$ |
| Modular multiplication | Yes | Yes | Yes |

#### 13.3.6. Exhaustive Verification

The original algorithm examines every ordered triple
of canonical representatives:

$$
(a,b,c)\in\mathbb{Z}_m^3
$$

The number of triples is:

$$
P(m)=m^3
$$

Each triple requires:

- Four modular addition calls.
- Four modular multiplication calls.

Assuming all comparisons succeed, the exact number
of modular function calls is:

$$
T(m)=8m^3
$$

Under the unit-cost arithmetic model, the time
complexity is:

$$
\Theta(m^3)
$$

#### 13.3.7. Optimization Through Commutativity

The exhaustive algorithm contains redundant comparisons.

For a commutative binary operation, consider:

$$
(a\star b)\star c=a\star(b\star c)
$$

Reversing the outer operands produces:

$$
(c\star b)\star a=c\star(b\star a)
$$

Applying commutativity:

$$
a\star(b\star c)=(a\star b)\star c
$$

This is equivalent to the original equality.

Therefore, checking $(a,b,c)$ is equivalent to
checking $(c,b,a)$.

Furthermore, when $a=c$:

$$
(a\star b)\star a=a\star(b\star a)
$$

This equality follows directly from commutativity.

Consequently, only triples satisfying the following
condition need to be examined:

$$
0\leq a<c<m
$$

The middle operand $b$ must still be allowed to take
every canonical value.

This optimization relies exclusively on commutativity
and does not assume associativity.

Restricting the operands to $a<b<c$ would not be
sufficient, because it would exclude additional
groupings and repeated operands.

#### 13.3.8. Optimized Python Implementation

```python
def verify_associativity(modulus: int) -> bool:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    for a in range(modulus):
        for b in range(modulus):
            for c in range(a + 1, modulus):
                if modular_add(
                    modular_add(a, b, modulus), c, modulus
                ) != modular_add(
                    a, modular_add(b, c, modulus), modulus
                ):
                    return False

                if modular_multiply(
                    modular_multiply(a, b, modulus), c, modulus
                ) != modular_multiply(
                    a, modular_multiply(b, c, modulus), modulus
                ):
                    return False

    return True
```

#### 13.3.9. Number of Iterations

The number of distinct pairs satisfying $a<c$ is:

$$
\binom{m}{2}=\frac{m(m-1)}{2}
$$

For each pair, the middle operand $b$ can take
$m$ different values.

Therefore, the number of triples is:

$$
P(m)=m\frac{m(m-1)}{2}
$$

Simplifying:

$$
P(m)=\frac{m^3-m^2}{2}
$$

Each triple requires eight modular function calls.

Consequently:

$$
T(m)=8\frac{m^3-m^2}{2}
$$

$$
T(m)=4m^3-4m^2
$$

The relative reduction in modular function calls is:

$$
R(m)=1-\frac{4m^3-4m^2}{8m^3}
$$

$$
R(m)=\frac{1}{2}+\frac{1}{2m}
$$

As the modulus increases, the reduction approaches 50%:

$$
\lim_{m\to\infty}R(m)=\frac{1}{2}
$$

#### 13.3.10. Time Complexity

The original algorithm performs:

$$
T_{\text{original}}(m)=8m^3
$$

The optimized algorithm performs:

$$
T_{\text{optimized}}(m)=4m^3-4m^2
$$

Removing constant factors and lower-order terms:

$$
\Theta(4m^3-4m^2)=\Theta(m^3)
$$

The optimization reduces the number of operations
without changing the asymptotic time complexity.

#### 13.3.11. Complexity with Respect to Input Bit Length

Let $n$ represent the number of bits required to
encode the positive modulus $m$.

Then:

$$
2^{n-1}\leq m\leq2^n-1
$$

For the largest modulus representable with $n$ bits,
the original number of modular function calls is:

$$
T(n)=8(2^n-1)^3
$$

The dominant term is proportional to:

$$
(2^n)^3=2^{3n}=8^n
$$

Therefore, under the unit-cost arithmetic model:

$$
\Theta(8^n)
$$

The optimized algorithm retains the same
asymptotic complexity.

Both implementations are exponential with respect
to the binary representation length of the modulus.

#### 13.3.12. Generalization of Polynomial Complexity

For a fixed positive exponent $k$, an algorithm
with complexity:

$$
\Theta(m^k)
$$

Has complexity with respect to the input bit length:

$$
\Theta((2^n)^k)
$$

Equivalently:

$$
\Theta((2^k)^n)
$$

| Numeric complexity | Bit-length complexity |
|---|---|
| $\Theta(m)$ | $\Theta(2^n)$ |
| $\Theta(m^2)$ | $\Theta(4^n)$ |
| $\Theta(m^3)$ | $\Theta(8^n)$ |
| $\Theta(m^4)$ | $\Theta(16^n)$ |
| $\Theta(m^5)$ | $\Theta(32^n)$ |

These bounds assume unit-cost arithmetic.

#### 13.3.13. Exponential Growth Factor

For an exponential growth function:

$$
f(n)=b^n
$$

Increasing the input length by $\Delta n$ bits
multiplies the growth function by:

$$
\frac{b^{n+\Delta n}}{b^n}=b^{\Delta n}
$$

For the associativity verification algorithm,
the exponential base is 8.

| Additional bits | Growth factor |
|---|---|
| 1 | 8 |
| 2 | 64 |
| 3 | 512 |
| 4 | 4096 |
| 5 | 32768 |

For example, increasing the modulus length from
128 to 132 bits multiplies the dominant growth
function by:

$$
8^{132-128}=8^4=4096
$$

This describes the growth of the dominant term,
not an exact measurement of execution time.

#### 13.3.14. Auxiliary Space Complexity

Despite using three nested loops, the algorithm
does not store all operand triples.

It maintains a constant number of variables,
iterators, and intermediate results.

Under the assumption that integers occupy a
constant amount of memory:

$$
\Theta(1)
$$

However, Python integers have arbitrary precision.

When memory is measured in bits, the integer values
maintained by the algorithm require space proportional
to the bit length of the modulus.

The unit-cost model also abstracts away the actual
cost of arbitrary-precision arithmetic.

#### 13.3.15. Complexity Comparison

| Metric | Original | Optimized |
|---|---|---|
| Operand triples | $m^3$ | $\frac{m^3-m^2}{2}$ |
| Modular function calls | $8m^3$ | $4m^3-4m^2$ |
| Time complexity | $\Theta(m^3)$ | $\Theta(m^3)$ |
| Complexity in input bits | $\Theta(8^n)$ | $\Theta(8^n)$ |
| Auxiliary space | $\Theta(1)$ | $\Theta(1)$ |

These bounds assume unit-cost arithmetic and
successful verification of all required triples.

#### 13.3.16. Cryptographic Relevance

Associativity is fundamental to the algebraic
structures underlying cryptographic algorithms.

Relevant applications include:

- Modular exponentiation.
- Repeated modular multiplication.
- Finite field arithmetic.
- Group operations.
- Elliptic curve arithmetic.
- Matrix multiplication.
- Polynomial arithmetic.
- Lattice-based cryptography.

Associativity allows operations to be regrouped
without changing their mathematical result.

This property enables important algorithmic
optimizations, including exponentiation by squaring,
which will be studied in a subsequent unit.

#### 13.3.17. Limitations and Security Considerations

Exhaustive verification for a particular modulus
does not constitute a general mathematical proof.

The optimized implementation assumes that the
operations being verified are commutative.

If this assumption does not hold, the optimization
may fail to detect associativity violations.

The implementation verifies modular addition and
multiplication only.

Modular subtraction is deliberately excluded
because it is not generally associative.

The exponential complexity with respect to input
bit length makes exhaustive verification impractical
for cryptographic-sized moduli.

The implementation is intended for educational
purposes and is not designed for constant-time
execution.

#### 13.3.18. Unit Testing

The implementation is tested using:

- Prime moduli.
- Composite moduli.
- Modulus 1.
- Modulus 2.
- Invalid moduli.

The optimized implementation preserves the behavior
of the original implementation for the tested inputs.

At this stage, the modular arithmetic test suite
contains 92 passing tests.

The current tests do not exercise the early-return
branches associated with failed associativity checks.
### 13.4. Distributivity

#### 13.4.1. Definition

Unlike commutativity and associativity, distributivity
describes the relationship between two binary operations.

A binary operation $\star$ is left-distributive over
another binary operation $\circ$ if:

$$
a\star(b\circ c)=(a\star b)\circ(a\star c)
$$

It is right-distributive if:

$$
(a\circ b)\star c=(a\star c)\circ(b\star c)
$$

When the outer operation is commutative, left
distributivity implies right distributivity.

#### 13.4.2. Distributivity of Multiplication over Addition

Modular multiplication is distributive over modular
addition for every positive modulus.

$$
a(b+c)\equiv ab+ac\pmod m
$$

Using the operand reduction property:

$$
(a((b+c)\bmod m))\bmod m
$$

$$
=(a(b+c))\bmod m
$$

Applying ordinary distributivity:

$$
=(ab+ac)\bmod m
$$

Reintroducing the intermediate modular reductions:

$$
=((ab\bmod m)+(ac\bmod m))\bmod m
$$

Therefore, distributivity is preserved under modular
reduction.

**Worked example:**

Let $a=5$, $b=6$, $c=4$, and $m=7$.

Without distributing:

$$
(5((6+4)\bmod7))\bmod7=1
$$

After distributing:

$$
((5\cdot6)\bmod7+(5\cdot4)\bmod7)\bmod7=1
$$

Both expressions produce the same result.

#### 13.4.3. Distributivity of Multiplication over Subtraction

Modular multiplication is also distributive over
modular subtraction for every positive modulus.

$$
a(b-c)\equiv ab-ac\pmod m
$$

Using the operand reduction property:

$$
(a((b-c)\bmod m))\bmod m
$$

$$
=(a(b-c))\bmod m
$$

$$
=(ab-ac)\bmod m
$$

$$
=((ab\bmod m)-(ac\bmod m))\bmod m
$$

**Worked example:**

$$
(5((6-4)\bmod7))\bmod7=3
$$

$$
((5\cdot6)\bmod7-(5\cdot4)\bmod7)\bmod7=3
$$

Unlike the commutativity and associativity of
subtraction, this property is not restricted to
moduli 1 and 2.

#### 13.4.4. Distributivity of Addition over Multiplication

Modular addition is not generally distributive
over modular multiplication.

Consider the following counterexample:

$$
a=2,\quad b=3,\quad c=4,\quad m=7
$$

The left-hand side is:

$$
(2+3\cdot4)\bmod7=0
$$

The right-hand side is:

$$
((2+3)(2+4))\bmod7=2
$$

Since the results differ, the property does not
hold for modulus 7.

To determine whether any positive modulus satisfies
this property universally, consider:

$$
a+bc\equiv(a+b)(a+c)\pmod m
$$

Expanding the right-hand side:

$$
a+bc\equiv a^2+ab+ac+bc\pmod m
$$

Simplifying:

$$
a^2+ab+ac-a\equiv0\pmod m
$$

Factoring:

$$
a(a+b+c-1)\equiv0\pmod m
$$

For every modulus $m\geq2$, choose:

$$
a=1,\quad b=1,\quad c=0
$$

Substitution gives:

$$
1(1+1+0-1)\equiv0\pmod m
$$

$$
1\equiv0\pmod m
$$

This requires the modulus to divide 1, which is
impossible for $m\geq2$.

For modulus 1, the property holds trivially because
zero is the only canonical representative.

Therefore, modular addition is distributive over
modular multiplication if and only if:

$$
m=1
$$

#### 13.4.5. Summary

| Outer operation | Inner operation | Distributive |
|---|---|---|
| Multiplication | Addition | Always |
| Multiplication | Subtraction | Always |
| Addition | Multiplication | Only $m=1$ |

#### 13.4.6. Exhaustive Verification

The original implementation examines every ordered
triple of canonical representatives:

$$
(a,b,c)\in\mathbb{Z}_m^3
$$

The number of triples is:

$$
P(m)=m^3
$$

For each triple, the algorithm verifies:

$$
a(b+c)\equiv ab+ac\pmod m
$$

$$
a(b-c)\equiv ab-ac\pmod m
$$

Each equality requires five modular function calls.

| Function | Addition check | Subtraction check | Total |
|---|---|---|---|
| Modular addition | 2 | 0 | 2 |
| Modular subtraction | 0 | 2 | 2 |
| Modular multiplication | 3 | 3 | 6 |
| Total | 5 | 5 | 10 |

Assuming all comparisons succeed, the exact number
of modular function calls is:

$$
T(m)=10m^3
$$

Under the unit-cost arithmetic model:

$$
\Theta(m^3)
$$

#### 13.4.7. Complexity with Respect to Input Bit Length

Let $n$ represent the number of bits required to
encode the positive modulus $m$.

$$
2^{n-1}\leq m\leq2^n-1
$$

For the largest modulus representable with $n$ bits:

$$
T(n)=10(2^n-1)^3
$$

The dominant term is proportional to:

$$
(2^n)^3=2^{3n}=8^n
$$

Therefore, under the unit-cost arithmetic model:

$$
\Theta(8^n)
$$

The algorithm is cubic with respect to the numeric
value of the modulus but exponential with respect
to its binary representation length.

#### 13.4.8. Auxiliary Space Complexity

The algorithm does not store the operand triples
in a collection.

It maintains a constant number of variables,
iterators, and intermediate results.

Under the assumption that integers occupy a
constant amount of memory:

$$
\Theta(1)
$$

Python integers have arbitrary precision, so their
actual memory requirements depend on their bit length.

The unit-cost model also abstracts away the actual
cost of arbitrary-precision arithmetic.

#### 13.4.9. Common Subexpression Elimination (CSE)

Common Subexpression Elimination is an optimization
technique that avoids evaluating identical
expressions multiple times.

The original implementation calculates the following
products twice per triple:

$$
ab\bmod m
$$

$$
ac\bmod m
$$

Both products can be calculated once and reused
in the two distributivity checks.

```python
ab = modular_multiply(a, b, modulus)
ac = modular_multiply(a, c, modulus)
```

The number of calls per triple changes as follows:

| Function | Original | Optimized |
|---|---|---|
| Modular addition | 2 | 2 |
| Modular subtraction | 2 | 2 |
| Modular multiplication | 6 | 4 |
| Total | 10 | 8 |

The resulting number of calls is:

$$
T_{\text{CSE}}(m)=8m^3
$$

The relative reduction is:

$$
R=1-\frac{8m^3}{10m^3}=0.2
$$

Therefore, CSE eliminates 20% of the original
modular function calls.

This optimization assumes deterministic operations
without relevant side effects.

#### 13.4.10. Loop-Invariant Code Motion (LICM)

Loop-Invariant Code Motion is an optimization
technique that moves computations outside a loop
when their results do not depend on that loop's
iteration variable.

Consider the following implementation:

```python
for a in range(modulus):
    for b in range(modulus):
        for c in range(modulus):
            ab = modular_multiply(a, b, modulus)
            ac = modular_multiply(a, c, modulus)
```

The product `ab` does not depend on `c`.

Therefore, it can be moved outside the innermost loop:

```python
for a in range(modulus):
    for b in range(modulus):
        ab = modular_multiply(a, b, modulus)

        for c in range(modulus):
            ac = modular_multiply(a, c, modulus)
```

The product `ab` is now calculated once per pair
instead of once per triple.

The resulting number of calls is:

$$
T_{\text{LICM}}(m)=m^2+7m^3
$$

The relative reduction compared with the original
implementation is:

$$
R(m)=1-\frac{7m^3+m^2}{10m^3}
$$

Simplifying:

$$
R(m)=\frac{3}{10}-\frac{1}{10m}
$$

As the modulus increases:

$$
\lim_{m\to\infty}R(m)=0.3
$$

The combined CSE and LICM optimizations approach
a 30% reduction in modular function calls.

#### 13.4.11. Optimization Through Symmetry

Additional redundant comparisons can be eliminated
by exploiting algebraic symmetry.

**Distributivity over addition**

Consider:

$$
a(b+c)\equiv ab+ac\pmod m
$$

Exchanging $b$ and $c$ produces:

$$
a(c+b)\equiv ac+ab\pmod m
$$

By commutativity of addition, both comparisons
are equivalent.

**Distributivity over subtraction**

Consider:

$$
a(b-c)\equiv ab-ac\pmod m
$$

Exchanging $b$ and $c$ produces:

$$
a(c-b)\equiv ac-ab\pmod m
$$

Using the following identities:

$$
c-b=-(b-c)
$$

$$
ac-ab=-(ab-ac)
$$

And the compatibility of multiplication with
additive negation:

$$
a(-x)=-(ax)
$$

The reversed equality is equivalent to:

$$
-a(b-c)\equiv-(ab-ac)\pmod m
$$

Negating both sides preserves congruence.

Consequently, the original and reversed comparisons
are mathematically equivalent.

Unlike addition, the numerical results of the
subtraction checks may differ after exchanging
the operands.

However, the validity of the equality is preserved.

This reasoning assumes that the implementations
respect the underlying algebraic identities,
including compatibility with additive negation.

Therefore, it is sufficient under these assumptions
to examine triples satisfying:

$$
0\leq b\leq c<m
$$

The diagonal cases where $b=c$ must be retained
because distributivity over addition does not
follow automatically from operand equality.

#### 13.4.12. Number of Iterations After Symmetry Reduction

The number of distinct pairs satisfying $b<c$ is:

$$
\frac{m(m-1)}{2}
$$

Including the $m$ diagonal pairs:

$$
\frac{m(m-1)}{2}+m
$$

Simplifying:

$$
\frac{m^2+m}{2}
$$

Since the operand $a$ can take $m$ different values,
the total number of triples is:

$$
P(m)=m\frac{m^2+m}{2}
$$

Therefore:

$$
P(m)=\frac{m^3+m^2}{2}
$$

The number of modular function calls consists of:

- One multiplication per pair $(a,b)$.
- Seven modular function calls per retained triple.

Consequently:

$$
T(m)=m^2+7\frac{m^3+m^2}{2}
$$

Simplifying:

$$
T(m)=\frac{7m^3+9m^2}{2}
$$

#### 13.4.13. Optimized Python Implementation

The final implementation combines three optimization
techniques:

- Common Subexpression Elimination.
- Loop-Invariant Code Motion.
- Symmetry reduction.

```python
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
```

The implementation verifies left distributivity.

Right distributivity follows from the commutativity
of multiplication, provided that this property
holds for the underlying operation.

#### 13.4.14. Combined Optimization Analysis

The relative reduction in modular function calls
compared with the original implementation is:

$$
R(m)=1-\frac{T_{\text{optimized}}(m)}
{T_{\text{original}}(m)}
$$

Substituting both expressions:

$$
R(m)=1-\frac{7m^3+9m^2}{20m^3}
$$

Simplifying:

$$
R(m)=0.65-\frac{0.45}{m}
$$

As the modulus increases:

$$
\lim_{m\to\infty}R(m)=0.65
$$

The combined optimizations approach a 65% reduction
in the number of modular function calls.

| Modulus | Original calls | Optimized calls | Reduction |
|---|---|---|---|
| 1 | 10 | 8 | 20% |
| 2 | 80 | 46 | 42.5% |
| 10 | 10000 | 3950 | 60.5% |
| 100 | 10000000 | 3545000 | 64.55% |
| 1000 | 10000000000 | 3504500000 | 64.955% |

These figures represent theoretical function call
counts, not measured execution times.

#### 13.4.15. Complexity Comparison

| Implementation | Modular function calls |
|---|---|
| Original | $10m^3$ |
| CSE | $8m^3$ |
| CSE + LICM | $7m^3+m^2$ |
| CSE + LICM + symmetry | $\frac{7m^3+9m^2}{2}$ |

All four implementations retain the same
asymptotic complexity under the unit-cost model.

| Metric | Original | Optimized |
|---|---|---|
| Time complexity | $\Theta(m^3)$ | $\Theta(m^3)$ |
| Complexity in input bits | $\Theta(8^n)$ | $\Theta(8^n)$ |
| Auxiliary space | $\Theta(1)$ | $\Theta(1)$ |

The optimizations reduce constant factors and
redundant computations without changing the
dominant asymptotic growth rate.

All exact function call counts assume that every
required comparison succeeds.

#### 13.4.16. Cryptographic Relevance

Distributivity is fundamental to the algebraic
structures used in classical and post-quantum
cryptography.

Relevant applications include:

- Modular arithmetic.
- Ring arithmetic.
- Finite field arithmetic.
- Polynomial multiplication.
- Matrix-vector multiplication.
- Lattice-based cryptography.
- Learning With Errors (LWE).
- Module Learning With Errors (Module-LWE).
- Module Short Integer Solution (Module-SIS).

For example, polynomial multiplication relies on
distributivity to expand products:

$$
(a+bx)(c+dx)=ac+(ad+bc)x+bdx^2
$$

When polynomial coefficients belong to a modular
ring, the same distributive property is preserved.

This is particularly relevant to ML-KEM and ML-DSA,
which operate on algebraic structures involving
polynomial rings and modules.

The optimization techniques studied in this section
are also relevant to cryptographic implementations,
where avoiding redundant arithmetic can improve
performance.

#### 13.4.17. Limitations and Security Considerations

Exhaustive verification for a finite set of moduli
does not constitute a general mathematical proof.

Symmetry reduction assumes that the underlying
operations satisfy the algebraic identities used
to establish equivalence between comparisons.

Consequently, the optimized verifier may fail to
detect certain implementation defects that a fully
exhaustive verifier would detect.

The reduction in function calls does not guarantee
an equivalent reduction in execution time.

Actual performance depends on factors such as:

- Integer representation.
- Arithmetic operation costs.
- Interpreter overhead.
- Memory access patterns.
- Hardware architecture.

Performance improvements must be validated through
benchmarking.

The implementation remains exponential with respect
to the bit length of the modulus and is therefore
unsuitable for exhaustive verification of
cryptographic-sized moduli.

The implementation is educational and is not
designed for constant-time execution.

#### 13.4.18. Unit Testing

The distributivity implementation is tested using:

- Prime moduli.
- Composite moduli.
- Modulus 1.
- Modulus 2.
- Invalid moduli.

The optimized implementation passes the same test
suite as the original implementation.

At this stage, the modular arithmetic test suite
contains 103 passing tests.

The current tests do not exercise the early-return
branches associated with failed distributivity checks.

The optimized verifier also does not independently
validate every algebraic assumption used by its
symmetry reduction.
### 13.5. Identity Elements

#### 13.5.1. Definition

An identity element is an element that leaves every
other element unchanged under a given binary operation.

A binary operation $\star$ on a set $S$ has an
identity element $e\in S$ if:

$$
\forall a\in S,\quad a\star e=e\star a=a
$$

An identity element must satisfy both conditions:

- Left identity: $e\star a=a$.
- Right identity: $a\star e=a$.

An element satisfying both conditions is called
a two-sided identity.

#### 13.5.2. Additive Identity

The additive identity in modular arithmetic is zero.

$$
(a+0)\bmod m=a\bmod m
$$

$$
(0+a)\bmod m=a\bmod m
$$

For every canonical representative $a\in\mathbb{Z}_m$:

$$
a\bmod m=a
$$

Therefore:

$$
e_{\text{add}}=0
$$

This property holds for every positive modulus.

#### 13.5.3. Multiplicative Identity

The multiplicative identity is the residue class
of one.

$$
(a\cdot1)\bmod m=a\bmod m
$$

$$
(1\cdot a)\bmod m=a\bmod m
$$

Its canonical representative is:

$$
e_{\text{mul}}=1\bmod m
$$

For every modulus $m\geq2$, the multiplicative
identity is represented by 1.

For modulus 1:

$$
1\bmod1=0
$$

Consequently, the additive and multiplicative
identities coincide when $m=1$.

#### 13.5.4. Identity Element of Modular Subtraction

Zero is always a right identity for modular
subtraction:

$$
(a-0)\bmod m=a\bmod m
$$

However, for zero to be a left identity:

$$
0-a\equiv a\pmod m
$$

Rearranging:

$$
2a\equiv0\pmod m
$$

For $m\geq2$, choosing $a=1$ gives:

$$
2\equiv0\pmod m
$$

Therefore, the modulus must divide 2.

For modulus 1, the property holds trivially.

Consequently, modular subtraction has a two-sided
identity if and only if:

$$
m\in\{1,2\}
$$

#### 13.5.5. Summary

| Operation | Identity | Valid moduli |
|---|---|---|
| Modular addition | $0$ | All positive moduli |
| Modular multiplication | $1\bmod m$ | All positive moduli |
| Modular subtraction | $0$ | Only $m=1,2$ |

#### 13.5.6. Python Implementation

```python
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
```

The implementation explicitly verifies both left
and right identities without relying on commutativity.

Modular subtraction is excluded because it does
not possess a two-sided identity for every
positive modulus.

#### 13.5.7. Computational Complexity

The algorithm examines all $m$ canonical
representatives.

Each iteration requires:

- Two modular addition calls.
- Two modular multiplication calls.

Assuming all comparisons succeed, the exact number
of modular function calls is:

$$
T(m)=4m
$$

Under the unit-cost arithmetic model:

$$
\Theta(m)
$$

Let $n$ represent the bit length of the modulus.

$$
2^{n-1}\leq m\leq2^n-1
$$

The worst-case number of modular function calls is:

$$
T(n)=4(2^n-1)
$$

Therefore, the complexity with respect to the
input bit length is:

$$
\Theta(2^n)
$$

The algorithm maintains a constant number of
variables and intermediate results.

| Metric | Complexity |
|---|---|
| Modular function calls | $4m$ |
| Time complexity | $\Theta(m)$ |
| Complexity in input bits | $\Theta(2^n)$ |
| Auxiliary space | $\Theta(1)$ |

These bounds assume unit-cost arithmetic.

#### 13.5.8. Cryptographic Relevance

Identity elements are essential to the definition
of algebraic inverses and structures such as
groups, rings, and fields.

Relevant cryptographic applications include:

- Modular multiplicative inverses.
- Modular exponentiation.
- RSA key generation.
- Elliptic curve group operations.
- Polynomial ring arithmetic.
- Lattice-based cryptography.

For example, RSA requires a private exponent $d$
satisfying:

$$
ed\equiv1\pmod{\varphi(N)}
$$

The value 1 represents the multiplicative identity.

Identity elements are also used to initialize
accumulators in arithmetic algorithms.

An additive accumulator starts at zero, while a
multiplicative accumulator starts at the
multiplicative identity.

#### 13.5.9. Limitations and Security Considerations

Exhaustive verification does not constitute a
general mathematical proof.

Although the algorithm is linear with respect to
the numeric value of the modulus, it is exponential
with respect to its binary representation length.

The implementation is educational and is not
designed for constant-time execution.

#### 13.5.10. Unit Testing

The implementation is tested using:

- Prime moduli.
- Composite moduli.
- Modulus 1.
- Modulus 2.
- Invalid moduli.

At this stage, the modular arithmetic test suite
contains 114 passing tests.

The current tests do not exercise the early-return
branches associated with failed identity checks.
### 13.6. Additive Inverse

#### 13.6.1. Definition

Given a binary operation $\star$ with identity
element $e$, an inverse of an element $a$ is an
element $b$ satisfying:

$$
a\star b=b\star a=e
$$

Since the additive identity is zero, the additive
inverse satisfies:

$$
a+b=0
$$

In ordinary arithmetic, the additive inverse
of $a$ is $-a$.

#### 13.6.2. Modular Additive Inverse

In modular arithmetic, the additive inverse
satisfies:

$$
a+b\equiv0\pmod m
$$

Rearranging:

$$
b\equiv-a\pmod m
$$

The canonical representative of the additive
inverse is therefore:

$$
b=(-a)\bmod m
$$

For example, given $a=3$ and $m=7$:

$$
(-3)\bmod7=4
$$

Verification:

$$
(3+4)\bmod7=0
$$

#### 13.6.3. Additive Inverse Table

The additive inverses in $\mathbb{Z}_7$ are:

| Element | Additive inverse |
|---|---|
| 0 | 0 |
| 1 | 6 |
| 2 | 5 |
| 3 | 4 |
| 4 | 3 |
| 5 | 2 |
| 6 | 1 |

Every element has an additive inverse,
regardless of whether the modulus is prime
or composite.

#### 13.6.4. Conditional Negation

Let $r$ be the canonical representative of $a$:

$$
r=a\bmod m
$$

The additive inverse can be computed without
performing an additional modular reduction:

$$
b=
\begin{cases}
0 & \text{if }r=0\\
m-r & \text{if }r\neq0
\end{cases}
$$

The zero case requires special handling because
$m-0=m$ is outside the canonical interval:

$$
0\leq b<m
$$

For every nonzero canonical representative:

$$
1\leq r\leq m-1
$$

Consequently:

$$
1\leq m-r\leq m-1
$$

The resulting additive inverse is therefore
always a canonical representative.

#### 13.6.5. Proof of Existence

For any positive modulus $m$ and any nonzero
canonical representative $a$, choose:

$$
b=m-a
$$

Then:

$$
(a+b)\bmod m
=(a+m-a)\bmod m
=m\bmod m
=0
$$

For $a=0$, choose $b=0$.

Therefore, every element of $\mathbb{Z}_m$
has an additive inverse.

#### 13.6.6. Proof of Uniqueness

Suppose that an element $a$ has two canonical
additive inverses, $b$ and $c$.

$$
a+b\equiv0\pmod m
$$

$$
a+c\equiv0\pmod m
$$

Subtracting both congruences:

$$
b-c\equiv0\pmod m
$$

Therefore:

$$
b\equiv c\pmod m
$$

Since both are canonical representatives of
the same equivalence class:

$$
b=c
$$

The canonical additive inverse is unique.

#### 13.6.7. Involution Property

Modular negation is an involution.

Applying negation twice returns the original
residue class:

$$
-(-a)\equiv a\pmod m
$$

When using canonical representatives:

$$
((-(-a\bmod m))\bmod m)=a\bmod m
$$

An element is its own additive inverse if:

$$
a\equiv-a\pmod m
$$

Equivalently:

$$
2a\equiv0\pmod m
$$

For odd moduli, zero is the only element
satisfying this property.

For even moduli, both zero and $m/2$
are their own additive inverses.

#### 13.6.8. Python Implementation

```python
def modular_negate(a: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    canonical = a % modulus

    if canonical == 0:
        return 0

    return modulus - canonical
```

The implementation:

- Validates the modulus.
- Reduces the input to its canonical representative.
- Handles zero explicitly.
- Computes the inverse using conditional subtraction.
- Supports positive and negative integers.
- Supports prime and composite moduli.
- Supports modulus 1.

Only one modular reduction is required.

#### 13.6.9. Computational Complexity

The algorithm performs a bounded number of
arithmetic operations without loops or recursion.

| Metric | Maximum |
|---|---|
| Modular reductions | 1 |
| Comparisons | 2 |
| Subtractions | 1 |
| Time complexity | $\Theta(1)$ |
| Auxiliary space | $\Theta(1)$ |

These complexity bounds assume the unit-cost
arithmetic model.

For arbitrary-precision integers, the actual
computational cost depends on the bit length
of the operands.

#### 13.6.10. Cryptographic Relevance

Additive inverses are fundamental to modular
arithmetic and algebraic structures.

Relevant applications include:

- Modular subtraction.
- Elliptic curve point negation.
- Finite field arithmetic.
- Polynomial negation.
- Polynomial ring arithmetic.
- Lattice-based cryptography.
- Module-LWE and Module-SIS constructions.

Unlike multiplicative inverses, additive inverses
exist for every element under every positive
modulus.

#### 13.6.11. Security Considerations

The implementation contains a conditional branch
whose execution depends on the reduced operand.

Python arbitrary-precision arithmetic does not
provide constant-time execution guarantees.

This implementation is intended for educational
purposes and must not be used directly for
production cryptographic operations involving
secret values.

#### 13.6.12. Unit Testing

The test suite verifies:

- Expected additive inverse values.
- Positive and negative inputs.
- Zero and multiples of the modulus.
- Prime and composite moduli.
- Modulus 1.
- Self-inverse elements.
- Invalid moduli.
- Canonical representative bounds.
- The additive inverse property.
- The involution property.

At this stage, the modular arithmetic test suite
contains 131 passing tests.
