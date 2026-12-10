# 07 — Primality Testing (Miller–Rabin)

## 1. Objectives
Distinguish primality testing, prime enumeration and factorization; implement deterministic trial division and probabilistic Miller–Rabin; analyze correctness, complexity and cryptographic applications.

## 2. Trial division
An integer N > 1 is composite if it has a divisor between 2 and floor(sqrt(N)). If both factors exceeded sqrt(N), their product would exceed N. Reject integers below 2, accept 2, reject other even integers, and test odd divisors through the inclusive square-root bound. Example: 221 = 13 × 17.

Implementation: `is_prime_trial_division(number)` in `foundations/number_theory.py`. Worst-case Θ(sqrt(N)) = Θ(2^(n/2)) modular checks for n-bit inputs; classical bit-cost upper bound O(n² 2^(n/2)). Constant number of integer variables, O(n) bits excluding arithmetic workspace.

## 3. Fermat test and its limitations
For prime p and gcd(a,p)=1, a^(p−1) ≡ 1 (mod p). Failure proves compositeness; success does not prove primality. For example, 341 = 11 × 31 passes base 2 because 2^10 ≡ 1 (mod 341). Carmichael numbers, such as 561 = 3 × 11 × 17, pass every coprime Fermat base. The full Fermat theorem proof is deferred to unit 1.9.

## 4. Miller–Rabin
For odd N > 3, uniquely decompose N−1 = 2^s d, where d is positive and odd. Select a uniformly random base a in [2,N−2]. Compute x_0 = a^d mod N and x_(i+1) = x_i² mod N. Accept a round if x_0=1 or any x_i=N−1 for 0 ≤ i < s. Otherwise reject the candidate. A later x_i=1 before encountering N−1 permits early rejection.

### Correctness for primes
Fermat's theorem gives x_s=1 for prime N. If x_0 is not 1, consider the first occurrence of 1 in the chain. Its predecessor is a square root of unity other than 1. In a prime modulus, (x−1)(x+1) ≡ 0 implies x=1 or x=−1, by Euclid's lemma. Therefore the predecessor must be N−1 and the round accepts. A rejected candidate is necessarily composite.

### Examples
- N=41, a=3: s=3, d=5; chain 38, 9, 40, 1. Accept.
- N=561, a=2: s=4, d=35; chain 263, 166, 67, 1, 1. Reject. The nontrivial root 67 gives gcd(66,561)=33 and gcd(68,561)=17.
- N=2047=23×89: base 2 is a strong liar (x_0=1); base 3 is a witness (x_0=1565).

## 5. Error probability
For any fixed odd composite N, at most one quarter of bases are strong liars (the group-theoretic proof is deferred to unit 1.11). Uniform independent bases yield false acceptance probability at most 4^(-k)=2^(-2k). For k=64 the bound is 2^(-128). This is not the posterior probability that an accepted candidate is composite. Repeating the same base does not amplify confidence. There are no false negatives for primes. Deterministic primality algorithms also exist.

## 6. Implementation
`foundations/primality.py`: `is_prime_miller_rabin(number: int, rounds: int = 64) -> bool`. Validate positive rounds first; reject numbers below 2; accept 2 and 3; reject other even numbers. Decompose with repeated integer division by 2. Generate bases using `secrets.randbelow(number - 3) + 2`. Reuse the project's square-and-multiply and modular multiplication functions. Use the inner `for ... else` to reject when no acceptable residue is found. Return True only after all rounds pass. The separate module avoids circular imports.

## 7. Complexity
Let n be the bit length of N, k the round count, and t the bit length of d. For odd N>3, t+s=n. Decomposition requires s≤n−1 iterations. Optimized square-and-multiply uses t−1+popcount(d) modular products, followed by at most s−1 squares. Thus each round uses O(n) modular products and the entire test O(kn) unit-cost operations, assuming unit-cost base generation. With classical O(n²) modular multiplication and expected linear-cost random base generation, the bit-cost bound is O(kn³); fixed k gives O(n³). Successive integer halvings contribute at most O(n²) bit operations under linear-cost division. Space: O(1) integer variables, O(n+log k) bits excluding arithmetic workspace. For fixed k, O(n) bits. These are models, not exact Python runtime predictions.

## 8. Cryptographic applications and limitations
RSA prime generation samples random odd n-bit candidates, filters small prime divisors (using a sieve-generated list), then applies primality testing. Expected odd candidates per prime are approximately n ln(2)/2, or 355 at 1024 bits. Secure randomness is essential. The educational default of 64 rounds is not a universal standards requirement; production implementations must follow applicable standards and use vetted libraries. The test is not a general factorization algorithm. Python educational code is not guaranteed constant-time.

## 9. Validation and results
- `tests/foundations/test_number_theory.py`: 30 new trial-division cases.
- `tests/foundations/test_primality.py`: 58 Miller–Rabin cases covering primes, deterministic witnesses, strong liars, liar followed by witness, invalid rounds, early returns, large Mersenne primes and large composites.
- Large prime exponents: 127, 521, 607, 1279, 2203. Large composites: 2^n−7 for n=256,512,1024,2048, divisible by 3; force base 3.
- Use pytest monkeypatch to control random bases reproducibly.
- User-reported result: 399 passing tests, 88 new tests, 20 cumulative functions.

## 10. References
- Handbook of Applied Cryptography, Chapter 4 (Public-Key Parameters).
- NIST FIPS 186-5, Digital Signature Standard, prime generation and primality testing appendices.
- Python documentation: `secrets`, `int.bit_length`; pytest documentation: `monkeypatch`.
