# 06 — Modular Exponentiation

## 1. Definition and reduction
For integer base a, non-negative exponent E and positive modulus m, compute a^E mod m in [0,m). The zero exponent returns 1 mod m, including the computational convention 0^0. Negative bases are supported. Modular reduction after each multiplication preserves congruence and prevents the full power from being materialized. For a k-bit modulus, two canonical operands produce a product of at most 2k bits before reduction.

## 2. Naive algorithm
Initialize r=1 mod m and repeat r=(r*a) mod m exactly E times. Induction gives r_i ≡ a^i mod m. For positive E of n bits, the multiplication count is Θ(E)=Θ(2^n). The zero exponent requires no multiplications.

## 3. Binary exponentiation
Write E=Σ b_i 2^i, where b_i∈{0,1}. Then a^E=Π a^(b_i 2^i). Repeated squaring computes successive powers, and the accumulator incorporates only powers corresponding to set bits. Right-to-left processing extracts the least significant bit with E%2 and removes it with E//2.

Example: 5^11 mod 13, with 11=1011 in binary:

| Accumulator | Base | Remaining exponent |
|---:|---:|---:|
|1|5|11|
|5|12|5|
|8|1|2|
|8|1|1|
|8|1|0|

Result: 8. Other examples: 7^13 mod 19=7; 11^25 mod 23=20.

## 4. Correctness
Let A and E denote the original inputs, and r,b,e the evolving state. The invariant is r*b^e ≡ A^E (mod m). Initialization follows from r=1 mod m and b=A mod m. If e=2q, the update (r,b² mod m,q) preserves the invariant. If e=2q+1, the update (r*b mod m,b² mod m,q) preserves it because rb(b²)^q=rb^(2q+1). For e>0, floor(e/2)<e, so the loop terminates. At e=0 the invariant gives r≡A^E, and canonicality gives the exact residue. The final square may be omitted because b^0=1.

## 5. Implementation
`modular_exponentiation_naive` and `modular_exponentiation_square_and_multiply` reuse `modular_multiply`. Both reject non-positive moduli and negative exponents with ValueError. The optimized loop is:

```python
accumulator = 1 % modulus
base %= modulus
while exponent > 0:
    if exponent % 2 == 1:
        accumulator = modular_multiply(accumulator, base, modulus)
    exponent //= 2
    if exponent > 0:
        base = modular_multiply(base, base, modulus)
return accumulator
```

## 6. Complexity
Let n be the bit length of a positive exponent, k the modulus bit length, and w(E) the Hamming weight. The loop executes n iterations. The original implementation performs n+w(E) modular multiplications; the optimized implementation performs n-1+w(E), ranging from n to 2n-1. For uniformly sampled n-bit exponents, the expected optimized count is (3n-1)/2. Both perform zero multiplications for E=0. The optimization saves one square but adds a branch, so a runtime improvement is not guaranteed.

Under a unit-cost arithmetic model the naive algorithm is exponential in n and binary exponentiation is linear in n. Under a schoolbook arithmetic model with O(k²) modular multiplication and reduction, the optimized bit-time upper bound is O(nk²+n²), including repeated exponent halving with linear-cost integer shifts. For n=k this is O(n³). These are model-dependent bounds, not exact Python timings. Initial reduction of an arbitrarily large base adds its own cost. Both algorithms use a constant number of integer variables; bounded working operands occupy O(n+k) bits, excluding arithmetic scratch space and the original unreduced base.

## 7. Cryptographic applications
- RSA: public and private primitives are modular exponentiations. E=65537 has 17 bits and Hamming weight 2, requiring 18 modular multiplications in our optimized implementation rather than 65537. Production encryption and signatures use OAEP and PSS respectively.
- Diffie–Hellman: with public p=23,g=5, private a=6,b=15, public A=8,B=19, both derive B^a mod p=A^b mod p=2. This follows from g^(ab)=g^(ba). Discrete logarithms recover an exponent modulo the group order; brute-force search over an n-bit candidate space can require Θ(2^n) candidates. Computing the shared secret is the computational Diffie–Hellman problem, not necessarily equivalent to recovering an exponent. Real deployments require appropriate groups, authentication and key derivation. Toy parameters are insecure.
- Miller–Rabin: efficiently computes a^d mod N, where N-1=2^s*d and d is odd. Details follow in Unit 1.7.
- Shor's algorithm threatens RSA and finite-field DH on sufficiently capable quantum computers.

## 8. Side-channel considerations
Conditional multiplication depends on secret exponent bits. Operation counts reveal Hamming weight in an idealized observation model; timing, power, electromagnetic and cache observations may reveal additional information. Regular operation patterns, constant-time arithmetic and RSA blinding are relevant countermeasures. Equal operation counts alone do not guarantee constant-time execution. Python educational code is not suitable for production secret-key operations.

## 9. Validation and results
21 naive tests and 27 binary exponentiation tests cover known results, negative bases, zero exponents, modulus one, invalid inputs, and comparison with Python's three-argument pow. Binary exponentiation is additionally tested with 256-, 512-, 1024- and 2048-bit exponents and moduli. All 311 cumulative tests passed according to the student's local execution after optimization. Two new functions; 18 cumulative functions.

## 10. Resources
- `src/cryptography_lab/foundations/modular_arithmetic.py`
- `tests/foundations/test_modular_arithmetic.py`
- RFC 8017 (RSA): https://www.rfc-editor.org/rfc/rfc8017
- NIST SP 800-56A Rev. 3 (key establishment): https://csrc.nist.gov/pubs/sp/800/56/a/r3/final
