# Greatest Common Divisor and Euclidean Algorithm

## 1. Introduction

The greatest common divisor (GCD) is a fundamental concept in number theory and cryptography. It is used to determine whether two integers are coprime and whether a modular multiplicative inverse exists.

### 1.1. Divisibility

An integer $d \neq 0$ divides an integer $a$ if there exists an integer $k$ such that:

$$a=dk$$

This relationship is denoted by:

$$d\mid a$$

Equivalently:

$$a\bmod d=0$$

### 1.2. Greatest Common Divisor

The greatest common divisor of two integers, not both zero, is the largest positive integer that divides both.

For example:

- Divisors of 12: 1, 2, 3, 4, 6, 12.
- Divisors of 18: 1, 2, 3, 6, 9, 18.
- Common divisors: 1, 2, 3, 6.

Therefore:

$$\gcd(12,18)=6$$

### 1.3. Coprime Integers

Two integers are coprime if their greatest common divisor is 1.

$$\gcd(a,b)=1$$

Coprimality does not require either integer to be prime.

For example:

$$\gcd(8,15)=1$$

Both integers are composite, but they are coprime.

## 2. Properties of the Greatest Common Divisor

### 2.1. Commutativity

$$\gcd(a,b)=\gcd(b,a)$$

The order of the operands does not affect the result.

### 2.2. Zero Operands

For every nonzero integer $a$:

$$\gcd(a,0)=|a|$$

Every nonzero integer divides zero. Therefore, the greatest common divisor is the absolute value of the nonzero operand.

By computational convention:

$$\gcd(0,0)=0$$

### 2.3. Negative Integers

The greatest common divisor is independent of the signs of its operands.

$$\gcd(a,b)=\gcd(|a|,|b|)$$

For example:

$$\gcd(-24,-36)=12$$

### 2.4. Identical Operands

$$\gcd(a,a)=|a|$$

## 3. Brute-Force Algorithm

### 3.1. Algorithm Description

For two nonzero integers, the greatest common divisor cannot exceed the absolute value of the smaller operand.

$$\gcd(a,b)\leq\min(|a|,|b|)$$

The brute-force algorithm searches for common divisors in descending order, starting from this upper bound.

The first common divisor found is necessarily the greatest common divisor.

### 3.2. Python Implementation

```python
def gcd_brute_force(a: int, b: int) -> int:
    if a == 0 and b == 0:
        return 0
    if a == 0:
        return abs(b)
    if b == 0:
        return abs(a)

    a, b = abs(a), abs(b)

    for i in range(min(a, b), 0, -1):
        if a % i == 0 and b % i == 0:
            return i

    return 1
```

### 3.3. Computational Complexity

For nonzero operands, let:

$$m=\min(|a|,|b|)$$

The exact number of iterations is:

$$T(a,b)=m-\gcd(a,b)+1$$

The best case occurs when the smaller operand divides the larger operand:

$$T_{\text{best}}\in\Theta(1)$$

The worst case occurs when the operands are coprime:

$$T_{\text{worst}}\in\Theta(m)$$

If the smaller operand has $n$ bits:

$$n=\lfloor\log_2 m\rfloor+1$$

Then:

$$2^{n-1}\leq m<2^n$$

Consequently, the worst-case iteration complexity is exponential with respect to the input bit length:

$$T_{\text{worst}}\in\Theta(2^n)$$

The auxiliary space complexity is constant under the unit-cost model:

$$S\in O(1)$$

These bounds count iterations and integer storage units rather than individual bit operations.

## 4. Euclidean Algorithm

### 4.1. Fundamental Property

The Euclidean algorithm is based on the following identity:

$$\boxed{\gcd(a,b)=\gcd(b,a\bmod b)}$$

For nonnegative integers $a$ and positive integers $b$, Euclidean division gives:

$$a=bq+r$$

Where:

$$0\leq r<b$$

Instead of searching for common divisors, the algorithm repeatedly replaces the operands with the divisor and the remainder.

### 4.2. Worked Example

Calculate:

$$\gcd(48,18)$$

First iteration:

$$48=18\cdot2+12$$

Second iteration:

$$18=12\cdot1+6$$

Third iteration:

$$12=6\cdot2+0$$

Therefore:

$$\gcd(48,18)=\gcd(18,12)=\gcd(12,6)=\gcd(6,0)=6$$

| Iteration | Dividend | Divisor | Quotient | Remainder |
|---|---:|---:|---:|---:|
| 1 | 48 | 18 | 2 | 12 |
| 2 | 18 | 12 | 1 | 6 |
| 3 | 12 | 6 | 2 | 0 |

The algorithm terminates when the remainder becomes zero. The last nonzero divisor is the greatest common divisor.

### 4.3. Operand Ordering

The Euclidean algorithm does not require its operands to be sorted.

If:

$$0\leq a<b$$

Then:

$$a\bmod b=a$$

Consequently:

$$\gcd(a,b)=\gcd(b,a)$$

For example:

$$24\bmod36=24$$

The first iteration automatically exchanges the operands:

$$\gcd(24,36)=\gcd(36,24)$$

### 4.4. Correctness Proof

To prove the fundamental property, we must demonstrate that $(a,b)$ and $(b,r)$ have exactly the same common divisors.

From Euclidean division:

$$a=bq+r$$

**First direction**

Suppose $d$ divides both $a$ and $b$.

Then there exist integers $x$ and $y$ such that:

$$a=dx$$

$$b=dy$$

Rearranging the Euclidean division equation:

$$r=a-bq$$

Substituting:

$$r=dx-dyq$$

Factoring:

$$r=d(x-yq)$$

Since $x-yq$ is an integer:

$$d\mid r$$

Therefore, every common divisor of $a$ and $b$ is also a common divisor of $b$ and $r$.

**Second direction**

Suppose $d$ divides both $b$ and $r$.

Then:

$$b=dx$$

$$r=dy$$

Substituting into the original equation:

$$a=dxq+dy$$

Factoring:

$$a=d(xq+y)$$

Since $xq+y$ is an integer:

$$d\mid a$$

Therefore, every common divisor of $b$ and $r$ is also a common divisor of $a$ and $b$.

Both pairs have exactly the same common divisors and