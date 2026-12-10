
# Learning Roadmap

## Post-Quantum Cryptography Lab

This document defines the complete learning curriculum,
from mathematical foundations to enterprise
post-quantum cryptographic migration.

### Current Progress

- Current phase: Phase 1 — Mathematical Foundations.
- Last completed unit: 1.7 — Primality Testing (Miller-Rabin).
- Current unit: 1.8 — Integer Factorization.
- Current topic: Introduction to Integer Factorization.
- Completed units in current phase: 7/15.
- Implemented Python functions: 20.
- Passing unit tests: 399.

### Completion Criteria

A learning unit is considered complete when its
theoretical foundations, exercises, implementations,
tests, and documentation have been completed,
where applicable.

---

## Phase 0 - Project Setup

- [x] 0.1. GitHub repository initialization.
- [x] 0.2. Python development environment.
- [x] 0.3. Modular project structure.
- [x] 0.4. Pytest and testing strategy.
- [x] 0.5. Official reference document collection.
- [x] 0.6. Document inventory and SHA-256 integrity hashes.

---

## Phase 1 - Mathematical Foundations

### 1.1. Modular Arithmetic — Completed

- [x] Euclidean division.
- [x] Modulo operation.
- [x] Negative integers.
- [x] Modular congruence.
- [x] Equivalence classes.
- [x] Canonical representatives.
- [x] Modular addition.
- [x] Modular subtraction.
- [x] Modular multiplication.
- [x] Algebraic properties.
  - [x] Closure.
  - [x] Commutativity.
  - [x] Associativity.
  - [x] Distributivity.
  - [x] Identity elements.
  - [x] Additive inverse.

#### Results

- 10 implemented Python functions.
- 131 passing unit tests.
- Mathematical proofs.
- Computational complexity analysis.
- Algorithm optimization.
- Technical documentation.

#### Resources

- [Modular arithmetic documentation](docs/mathematics/01-modular-arithmetic.md)
- [Python implementation](src/cryptography_lab/foundations/modular_arithmetic.py)
- [Unit tests](tests/foundations/test_modular_arithmetic.py)


### 1.2. Modular Multiplicative Inverse — Completed

- [x] Definition of multiplicative inverses.
- [x] Existence conditions.
- [x] Coprime integers.
- [x] Prime and composite moduli.
- [x] Zero divisors.
- [x] Uniqueness of multiplicative inverses.
- [x] Brute-force inverse algorithm.
- [x] Computational complexity.
- [x] Cryptographic applications.
- [x] Unit testing.

#### Results

- 1 implemented Python function.
- 25 additional passing unit tests.
- 156 cumulative passing unit tests.
- Mathematical proofs.
- Computational complexity analysis.
- Technical documentation.

#### Resources

- [Mathematical notes](docs/mathematics/02-multiplicative-inverse.md)
- [Python implementation](src/cryptography_lab/foundations/modular_arithmetic.py)
- [Unit tests](tests/foundations/test_modular_arithmetic.py)

### 1.3. Greatest Common Divisor — Completed

- [x] Divisibility.
- [x] Definition of the greatest common divisor.
- [x] Properties of the greatest common divisor.
- [x] Coprime integers.
- [x] Handling negative integers and zero operands.
- [x] Brute-force GCD algorithm.
- [x] Euclidean algorithm.
- [x] Mathematical correctness proof.
- [x] Termination proof.
- [x] Computational complexity analysis.
- [x] Complexity with respect to input bit length.
- [x] Cryptographic applications.
- [x] Unit testing.

#### Results

- 2 implemented Python functions.
- 40 additional passing unit tests.
- 196 cumulative passing unit tests.
- Mathematical correctness and termination proofs.
- Comparison of exponential and linear iteration complexity with respect to input bit length.
- Mathematical documentation.

#### Resources

- [Mathematical notes](docs/mathematics/03-greatest-common-divisor.md)
- [Python implementation](src/cryptography_lab/foundations/number_theory.py)
- [Unit tests](tests/foundations/test_number_theory.py)

### 1.4. Bézout's Identity and Extended Euclidean Algorithm — Completed

- [x] Bézout's identity.
- [x] Bézout coefficients.
- [x] Relationship with modular multiplicative inverses.
- [x] Back substitution.
- [x] Extended Euclidean algorithm.
- [x] Mathematical proof of correctness.
- [x] Negative integers and zero operands.
- [x] Python implementation.
- [x] Efficient modular multiplicative inverse.
- [x] Computational complexity.
- [x] Comparison with brute-force algorithms.
- [x] Cryptographic applications.
- [x] Unit testing.

#### Results

- 2 Python functions implemented:
  - `gcd_extended_euclidean`
  - `modular_inverse_euclidean`
- 50 additional unit tests.
- 246 cumulative passing unit tests.
- Constructive proof of Bézout's identity.
- Linear worst-case iteration complexity with respect to input bit length.
- Efficient modular inverse calculation.
- Educational RSA private exponent calculation.
- Complete mathematical and technical documentation.

#### Resources

- [Mathematical notes](docs/mathematics/04-bezout-identity.md)
- [Number theory implementation](src/cryptography_lab/foundations/number_theory.py)
- [Modular arithmetic implementation](src/cryptography_lab/foundations/modular_arithmetic.py)
- [Number theory tests](tests/foundations/test_number_theory.py)
- [Modular arithmetic tests](tests/foundations/test_modular_arithmetic.py)

### 1.5. Prime Numbers and Sieve of Eratosthenes — Completed

- [x] Definition of prime and composite numbers.
- [x] Fundamental properties of prime numbers.
- [x] Square root bound for trial division.
- [x] Elimination of redundant divisor candidates.
- [x] Fundamental theorem of arithmetic.
- [x] Uniqueness of prime factorization.
- [x] Euclid's proof of the infinitude of primes.
- [x] Prime-counting function.
- [x] Prime number theorem.
- [x] Prime number distribution and density.
- [x] Probability of generating prime candidates.
- [x] Expected number of attempts for prime generation.
- [x] Optimization through odd candidate selection.
- [x] Trial division complexity analysis.
- [x] Sieve of Eratosthenes.
  - [x] Algorithm fundamentals.
  - [x] Elimination of composite numbers.
  - [x] Starting composite marking at the square of each prime.
  - [x] Square root processing boundary.
  - [x] Mathematical justification of algorithm optimizations.
- [x] Python implementation.
- [x] Sum of reciprocals of prime numbers.
- [x] Introduction to Mertens' second theorem.
- [x] Temporal complexity analysis.
- [x] Spatial complexity analysis.
- [x] Complexity with respect to input bit length.
- [x] Memory requirements and scalability limitations.
- [x] Introduction to segmented sieves.
- [x] Cryptographic applications.
  - [x] RSA prime generation foundations.
  - [x] Small-prime candidate filtering.
  - [x] Limitations of exhaustive prime enumeration.
  - [x] Introduction to probabilistic primality testing.
- [x] Unit testing and edge-case validation.

#### Results

- 1 Python function implemented:
  - `sieve_of_eratosthenes`
- 17 additional passing unit tests.
- 263 cumulative passing unit tests.
- 16 cumulative implemented Python functions.
- Mathematical proof of the infinitude of primes.
- Mathematical justification of sieve optimizations.
- Prime number density and generation probability analysis.
- Expected linear candidate count with respect to prime bit length.
- Optimized prime enumeration algorithm.
- Time complexity: O(N log log N).
- Auxiliary space complexity: Θ(N).
- Time complexity with respect to input bit length: O(2ⁿ log n).
- Auxiliary space complexity with respect to input bit length: Θ(2ⁿ).
- Analysis of cryptographic scalability limitations.
- Understanding of prime enumeration, primality testing, and integer factorization as distinct computational problems.
- Mathematical and technical documentation.

#### Resources

- [Mathematical notes](docs/mathematics/05-prime-numbers-and-sieve.md)
- [Number theory implementation](src/cryptography_lab/foundations/number_theory.py)
- [Number theory tests](tests/foundations/test_number_theory.py)

### 1.6 — Modular Exponentiation (Square-and-Multiply)

**Status:** Completed

#### Modular Exponentiation Fundamentals

- [x] Definition of modular exponentiation.
- [x] Base, exponent and modulus.
- [x] Canonical modular representation.
- [x] Negative bases and zero exponents.
- [x] Modular reduction during exponentiation.
- [x] Intermediate integer growth.
- [x] Relationship between operand bit lengths and product bit length.

#### Naive Modular Exponentiation

- [x] Repeated modular multiplication.
- [x] Accumulator initialization.
- [x] Python implementation.
- [x] Input validation and edge cases.
- [x] Exact multiplication count.
- [x] Exponential complexity with respect to exponent bit length.
- [x] Auxiliary space complexity.

#### Square-and-Multiply

- [x] Repeated squaring.
- [x] Binary representation of integers.
- [x] Binary decomposition of exponents.
- [x] Exponentiation through selected powers.
- [x] Least significant bit extraction.
- [x] Right-to-left binary exponentiation.
- [x] Conditional accumulator multiplication.
- [x] Modular squaring.
- [x] Exponent reduction through integer division.
- [x] Manual execution tables.

#### Mathematical Correctness

- [x] Definition of the loop invariant.
- [x] Invariant initialization.
- [x] Invariant preservation for even exponents.
- [x] Invariant preservation for odd exponents.
- [x] Algorithm termination.
- [x] Correctness of the final canonical result.

#### Python Implementation

- [x] Implementation of `modular_exponentiation_naive`.
- [x] Implementation of `modular_exponentiation_square_and_multiply`.
- [x] Reuse of modular multiplication.
- [x] Positive modulus validation.
- [x] Non-negative exponent validation.
- [x] Support for arbitrary-precision integers.
- [x] Support for modulus one.
- [x] Comparison against Python's built-in modular exponentiation.

#### Computational Complexity

- [x] Exponent value versus exponent bit length.
- [x] Exact iteration count.
- [x] Hamming weight.
- [x] Exact modular multiplication count.
- [x] Best-case complexity.
- [x] Worst-case complexity.
- [x] Average multiplication count for uniform exponents.
- [x] Comparison with naive exponentiation.
- [x] Unit-cost arithmetic model.
- [x] Schoolbook multiplication cost model.
- [x] Bit complexity of modular multiplication.
- [x] Accumulated cost of exponent halving.
- [x] Combined bit-time complexity.
- [x] Constant variable count versus bit-space complexity.
- [x] Scalability analysis for cryptographic operand sizes.

#### Algorithm Optimization

- [x] Identification of the unnecessary final modular square.
- [x] Reordering exponent reduction and modular squaring.
- [x] Optimized modular multiplication count.
- [x] Updated best-case and worst-case operation counts.
- [x] Analysis of optimization trade-offs.
- [x] Regression testing after optimization.

#### Cryptographic Applications

- [x] RSA encryption and decryption primitives.
- [x] RSA signature and verification primitives.
- [x] Analysis of RSA public exponent 65537.
- [x] Diffie-Hellman public parameters.
- [x] Diffie-Hellman private and public keys.
- [x] Shared secret computation.
- [x] Mathematical justification of shared secret equality.
- [x] Introduction to the discrete logarithm problem.
- [x] Brute-force discrete logarithm complexity.
- [x] Introduction to specialized discrete logarithm algorithms.
- [x] Introduction to modular exponentiation in Miller-Rabin.
- [x] Quantum computing implications for RSA and Diffie-Hellman.

#### Cryptographic Security Considerations

- [x] Secret-dependent conditional execution.
- [x] Hamming weight information leakage.
- [x] Timing attacks.
- [x] Power analysis.
- [x] Electromagnetic side channels.
- [x] Cache-based side channels.
- [x] Introduction to constant-time implementations.
- [x] Introduction to Square-and-Multiply-Always.
- [x] Introduction to Montgomery Ladder.
- [x] Introduction to RSA blinding.
- [x] Limitations of educational cryptographic implementations.

#### Testing and Documentation

- [x] Known-result test cases.
- [x] Negative base test cases.
- [x] Zero exponent test cases.
- [x] Modulus one test cases.
- [x] Invalid modulus test cases.
- [x] Invalid exponent test cases.
- [x] Validation against Python's built-in `pow`.
- [x] Large integer tests with 256-bit operands.
- [x] Large integer tests with 512-bit operands.
- [x] Large integer tests with 1024-bit operands.
- [x] Large integer tests with 2048-bit operands.
- [x] Full regression test suite.
- [x] Technical documentation.

#### Results

- 2 new mathematical functions implemented.
- 18 cumulative mathematical functions implemented.
- 21 additional naive modular exponentiation tests.
- 27 additional Square-and-Multiply tests.
- 48 additional unit tests.
- 311 cumulative passing unit tests.
- Mathematical correctness established through a loop invariant.
- Exponential-to-linear reduction in modular multiplication count relative to exponent bit length.
- Optimized multiplication count: n - 1 + w(e), for positive exponents.
- Worst-case multiplication count: 2n - 1.
- Model-dependent bit-time upper bound: O(nk² + n²).
- Auxiliary bounded-operand bit-space complexity: O(n + k).
- Practical understanding of modular exponentiation in RSA, Diffie-Hellman and primality testing.
- Understanding of secret-dependent execution and side-channel risks.
- Technical documentation completed.

#### Resources

- `src/cryptography_lab/foundations/modular_arithmetic.py`
- `tests/foundations/test_modular_arithmetic.py`
- `docs/mathematics/06-modular-exponentiation.md`

---

### 1.7 — Primality Testing (Miller-Rabin)

#### Theoretical Foundations

- [x] Distinguish prime enumeration, primality testing and integer factorization.
- [x] Understand deterministic and probabilistic primality testing.
- [x] Understand one-sided error.
- [x] Understand the square-root bound for trial division.
- [x] Analyze Fermat's Little Theorem as a primality criterion.
- [x] Understand Fermat pseudoprimes.
- [x] Understand Carmichael numbers.
- [x] Understand the decomposition N − 1 = 2^s · d.
- [x] Understand modular squaring chains.
- [x] Understand trivial and nontrivial square roots of unity.
- [x] Understand Miller-Rabin acceptance and rejection conditions.
- [x] Understand strong witnesses and strong liars.
- [x] Analyze the Miller-Rabin false acceptance probability.
- [x] Understand the importance of independent and uniformly distributed bases.

#### Mathematical Analysis

- [x] Prove the square-root bound for trial division.
- [x] Analyze the limitations of Fermat-based primality testing.
- [x] Prove that prime moduli have only trivial square roots of unity.
- [x] Prove that prime candidates always pass Miller-Rabin.
- [x] Demonstrate that a failed round proves compositeness.
- [x] Analyze the probability bound of 4^(-k).
- [x] Distinguish conditional false acceptance probability from posterior probability.

The full proof of Fermat's Little Theorem is deferred to Unit 1.9. The group-theoretic proof of the strong liar bound is deferred to Unit 1.11.

#### Manual Exercises

- [x] Perform primality testing through trial division.
- [x] Identify Fermat pseudoprimes.
- [x] Analyze Carmichael numbers.
- [x] Decompose odd candidates into powers of two and odd factors.
- [x] Calculate modular squaring chains.
- [x] Identify nontrivial square roots of unity.
- [x] Recover factors using nontrivial square roots and GCD.
- [x] Execute Miller-Rabin rounds manually.
- [x] Identify strong witnesses and strong liars.
- [x] Calculate the required number of rounds for a target error bound.

#### Python Implementation

- [x] Implement `is_prime_trial_division`.
- [x] Optimize trial division by excluding even divisors.
- [x] Use integer square roots.
- [x] Create the primality testing module.
- [x] Implement `is_prime_miller_rabin`.
- [x] Validate candidate numbers and round counts.
- [x] Implement odd factor decomposition.
- [x] Reuse modular exponentiation.
- [x] Reuse modular multiplication.
- [x] Generate secure random bases using `secrets`.
- [x] Implement early composite rejection.
- [x] Avoid circular module dependencies.

#### Testing and Validation

- [x] Test deterministic primality testing.
- [x] Test known prime numbers.
- [x] Test known composite numbers.
- [x] Test Fermat pseudoprimes and Carmichael numbers.
- [x] Test strong witnesses.
- [x] Test strong liars.
- [x] Test multiple rounds with different bases.
- [x] Control random base generation using pytest monkeypatch.
- [x] Test invalid round counts.
- [x] Test boundary conditions.
- [x] Test early return behavior.
- [x] Test large Mersenne primes.
- [x] Test 256-bit composite numbers.
- [x] Test 512-bit composite numbers.
- [x] Test 1024-bit composite numbers.
- [x] Test 2048-bit composite numbers.
- [x] Execute the complete regression test suite.

#### Computational Complexity

- [x] Analyze trial division complexity.
- [x] Analyze odd factor decomposition complexity.
- [x] Analyze modular exponentiation complexity per round.
- [x] Analyze successive modular squaring complexity.
- [x] Analyze the impact of the number of rounds.
- [x] Distinguish unit-cost and bit-complexity models.
- [x] Derive the O(kn) unit-cost upper bound.
- [x] Derive the O(kn³) classical bit-complexity upper bound.
- [x] Analyze auxiliary space complexity.
- [x] Compare exponential and polynomial scalability.

#### Cryptographic Applications

- [x] Understand RSA prime candidate generation.
- [x] Understand small-prime prefiltering.
- [x] Combine the Sieve of Eratosthenes with primality testing.
- [x] Understand probabilistic prime acceptance.
- [x] Understand cryptographically secure random base generation.
- [x] Understand the risks of repeated deterministic bases.
- [x] Understand educational implementation limitations.
- [x] Distinguish primality testing from integer factorization.

#### Results

| Metric | Result |
|---|---:|
| New implemented functions | 2 |
| Trial division tests | 30 |
| Miller-Rabin tests | 58 |
| New tests | 88 |
| Total implemented functions | 20 |
| Total passing tests | 399 |
| Default Miller-Rabin rounds | 64 |
| Fixed-composite false acceptance bound | 2^(-128) |
| Trial division worst-case modular checks | Θ(2^(n/2)) |
| Miller-Rabin unit-cost upper bound | O(kn) |
| Miller-Rabin classical bit-cost upper bound | O(kn³) |
| Miller-Rabin auxiliary space, fixed rounds | O(n) bits |

#### Resources

- `src/cryptography_lab/foundations/number_theory.py`
- `src/cryptography_lab/foundations/primality.py`
- `tests/foundations/test_number_theory.py`
- `tests/foundations/test_primality.py`
- `docs/mathematics/07-primality-testing.md`

**Status: Completed**

### Remaining Units

- [ ] 1.8. Integer factorization and Pollard's Rho.
- [ ] 1.9. Fermat's little theorem and Euler's totient function.
- [ ] 1.10. Chinese remainder theorem.
- [ ] 1.11. Abstract algebra: groups, rings, and fields.
- [ ] 1.12. Linear algebra: vectors and matrices.
- [ ] 1.13. Polynomials and modular polynomial arithmetic.
- [ ] 1.14. Probability, distributions, entropy, and randomness.
- [ ] 1.15. Computational complexity and algorithm analysis.

### Deliverables

- Mathematical foundations Python library.
- Mathematical proofs and technical documentation.
- Unit tests and edge-case validation.
- Computational complexity analysis.
- Performance benchmarks.

### Resources

- [Mathematical documentation](docs/mathematics/)
- [Python implementations](src/cryptography_lab/foundations/)
- [Unit tests](tests/foundations/)
- [Benchmarks](benchmarks/foundations/)

---

## Phase 2 - Classical Cryptography

- [ ] 2.1. Principles of cryptography.
- [ ] 2.2. Confidentiality, integrity, authentication, and non-repudiation.
- [ ] 2.3. Kerckhoffs's principle and security models.
- [ ] 2.4. Pseudorandom generators and CSPRNGs.
- [ ] 2.5. Binary operations and XOR.
- [ ] 2.6. Stream ciphers.
- [ ] 2.7. Block ciphers.
- [ ] 2.8. AES and its mathematical foundations.
- [ ] 2.9. Block cipher modes: ECB, CBC, CTR, and GCM.
- [ ] 2.10. ChaCha20 and Poly1305.
- [ ] 2.11. Cryptographic hash functions.
- [ ] 2.12. SHA-256, SHA-3, and SHAKE.
- [ ] 2.13. Message authentication codes and HMAC.
- [ ] 2.14. Key derivation: HKDF, PBKDF2, and Argon2.
- [ ] 2.15. Public-key cryptography.
- [ ] 2.16. RSA key generation, encryption, and decryption.
- [ ] 2.17. RSA-OAEP and RSA-PSS.
- [ ] 2.18. Discrete logarithm problem.
- [ ] 2.19. Diffie-Hellman key exchange.
- [ ] 2.20. Elliptic curve cryptography.
- [ ] 2.21. Elliptic curve point addition and scalar multiplication.
- [ ] 2.22. ECDH and X25519.
- [ ] 2.23. Digital signatures: ECDSA, Schnorr, and EdDSA.
- [ ] 2.24. Cryptographic attacks and side-channel attacks.
- [ ] 2.25. Bitcoin cryptography case study.

### Deliverables

- Educational symmetric cryptographic implementations.
- Educational RSA implementation.
- Diffie-Hellman implementation.
- Elliptic curve arithmetic library.
- Digital signature implementations.
- Classical cryptographic benchmarks.

### Resources

- [Classical cryptography documentation](docs/classical-cryptography/)

---

## Phase 3 - Applied Cryptography and Protocols

- [ ] 3.1. Cryptographic key lifecycle management.
- [ ] 3.2. PEM, DER, PKCS, and ASN.1 formats.
- [ ] 3.3. Public Key Infrastructure (PKI).
- [ ] 3.4. X.509 certificates.
- [ ] 3.5. Certificate authorities.
- [ ] 3.6. Certificate chains and trust models.
- [ ] 3.7. Certificate revocation: CRL and OCSP.
- [ ] 3.8. TLS 1.2.
- [ ] 3.9. TLS 1.3.
- [ ] 3.10. Mutual TLS.
- [ ] 3.11. SSH cryptographic mechanisms.
- [ ] 3.12. IPsec and VPN technologies.
- [ ] 3.13. JWT, JWS, and JWE.
- [ ] 3.14. Code signing and artifact signing.
- [ ] 3.15. HSM, TPM, and KMS.
- [ ] 3.16. OpenSSL and cryptographic providers.
- [ ] 3.17. Protocol analysis with Wireshark.
- [ ] 3.18. Insecure cryptographic configuration detection.

### Deliverables

- Private PKI laboratory.
- Certificate generation and validation tools.
- TLS and mutual TLS laboratories.
- SSH cryptographic analysis.
- Cryptographic protocol inspection.

### Resources

- [Protocol documentation](docs/protocols/)
- [PKI laboratory](labs/pki/)
- [TLS laboratory](labs/tls/)
- [OpenSSL laboratory](labs/openssl/)
- [SSH laboratory](labs/ssh/)

---

## Phase 4 - Quantum Computing

- [ ] 4.1. Classical versus quantum computing.
- [ ] 4.2. Complex numbers.
- [ ] 4.3. Complex vector spaces.
- [ ] 4.4. Qubits.
- [ ] 4.5. Quantum superposition.
- [ ] 4.6. Quantum measurement and probabilities.
- [ ] 4.7. Quantum gates.
- [ ] 4.8. Quantum entanglement.
- [ ] 4.9. Quantum circuits.
- [ ] 4.10. Quantum Fourier Transform.
- [ ] 4.11. Shor's algorithm.
- [ ] 4.12. Grover's algorithm.
- [ ] 4.13. Quantum circuit simulation with Python and Qiskit.
- [ ] 4.14. Quantum error correction.
- [ ] 4.15. Cryptographically Relevant Quantum Computers (CRQC).
- [ ] 4.16. Quantum impact on classical cryptography.
- [ ] 4.17. Harvest Now, Decrypt Later (HNDL).

### Deliverables

- Quantum circuit simulations.
- Educational Shor and Grover demonstrations.
- Classical versus quantum complexity analysis.
- Quantum cryptographic threat assessment.

### Resources

- [Quantum computing documentation](docs/quantum-computing/)

---

## Phase 5 - Post-Quantum Mathematical Foundations

- [ ] 5.1. Mathematical lattices.
- [ ] 5.2. Lattice bases.
- [ ] 5.3. Linear independence.
- [ ] 5.4. Determinants and fundamental volume.
- [ ] 5.5. Orthogonality and Gram-Schmidt.
- [ ] 5.6. Shortest Vector Problem (SVP).
- [ ] 5.7. Closest Vector Problem (CVP).
- [ ] 5.8. Short Integer Solution (SIS).
- [ ] 5.9. Lattice basis reduction and LLL algorithm.
- [ ] 5.10. Learning With Errors (LWE).
- [ ] 5.11. Error distributions and noise.
- [ ] 5.12. Ring Learning With Errors (Ring-LWE).
- [ ] 5.13. Module Learning With Errors (Module-LWE).
- [ ] 5.14. Module Short Integer Solution (Module-SIS).
- [ ] 5.15. Polynomial quotient rings.
- [ ] 5.16. Polynomial multiplication.
- [ ] 5.17. Number Theoretic Transform (NTT).
- [ ] 5.18. Compression, encoding, and sampling.
- [ ] 5.19. Code-based mathematical problems.
- [ ] 5.20. Hash-based signature foundations.

### Deliverables

- Lattice arithmetic implementations.
- Educational lattice problem solvers.
- LWE and Module-LWE demonstrations.
- Modular polynomial arithmetic library.
- Number Theoretic Transform implementation.
- Mathematical complexity analysis.

### Resources

- [Mathematical documentation](docs/mathematics/)
- [Lattice implementations](src/cryptography_lab/post_quantum/lattices/)
- [LWE implementations](src/cryptography_lab/post_quantum/learning_with_errors/)

---

## Phase 6 - Post-Quantum Cryptographic Algorithms

- [ ] 6.1. Post-quantum cryptographic families.
- [ ] 6.2. IND-CPA and IND-CCA security models.
- [ ] 6.3. Key Encapsulation Mechanisms (KEMs).
- [ ] 6.4. Fujisaki-Okamoto transformation.
- [ ] 6.5. CRYSTALS-Kyber.
- [ ] 6.6. ML-KEM — FIPS 203.
- [ ] 6.7. ML-KEM key generation.
- [ ] 6.8. ML-KEM encapsulation and decapsulation.
- [ ] 6.9. CRYSTALS-Dilithium.
- [ ] 6.10. ML-DSA — FIPS 204.
- [ ] 6.11. ML-DSA signature generation and verification.
- [ ] 6.12. SPHINCS+.
- [ ] 6.13. SLH-DSA — FIPS 205.
- [ ] 6.14. Hash-based signatures and Merkle trees.
- [ ] 6.15. Stateful hash-based signatures: LMS and XMSS.
- [ ] 6.16. Other post-quantum algorithms and families.
- [ ] 6.17. Hybrid cryptographic mechanisms.
- [ ] 6.18. Shared-secret combiners.
- [ ] 6.19. Test vectors and implementation validation.
- [ ] 6.20. Classical versus post-quantum benchmarks.
- [ ] 6.21. Open Quantum Safe and liboqs.
- [ ] 6.22. Production cryptographic library integration.

### Primary Standards

- NIST FIPS 203 — ML-KEM.
- NIST FIPS 204 — ML-DSA.
- NIST FIPS 205 — SLH-DSA.
- NIST SP 800-227 — Key Encapsulation Mechanisms.

### Deliverables

- Educational ML-KEM implementation.
- Educational ML-DSA implementation.
- Educational SLH-DSA implementation.
- Official test-vector validation.
- Hybrid cryptographic experiments.
- Post-quantum performance benchmarks.

### Resources

- [Post-quantum documentation](docs/post-quantum-cryptography/)
- [Post-quantum implementations](src/cryptography_lab/post_quantum/)
- [Post-quantum benchmarks](benchmarks/post_quantum/)
- [Official references](REFERENCES.md)

---

## Phase 7 - Post-Quantum Migration and Crypto-Agility

- [ ] 7.1. CCN post-quantum migration roadmap.
- [ ] 7.2. NSA CNSA 2.0.
- [ ] 7.3. NIST post-quantum transition strategy.
- [ ] 7.4. European Union migration roadmap.
- [ ] 7.5. Regulatory framework comparison.
- [ ] 7.6. Quantum Risk Assessment.
- [ ] 7.7. Asset and data classification.
- [ ] 7.8. Data confidentiality lifetime.
- [ ] 7.9. Cryptographic inventory.
- [ ] 7.10. Cryptographic discovery.
- [ ] 7.11. Static source code analysis.
- [ ] 7.12. Binary cryptographic detection.
- [ ] 7.13. Network cryptographic discovery.
- [ ] 7.14. Cryptographic Bill of Materials (CBOM).
- [ ] 7.15. CycloneDX.
- [ ] 7.16. Crypto-agility principles.
- [ ] 7.17. Cryptographic provider abstraction.
- [ ] 7.18. Centralized cryptographic policy management.
- [ ] 7.19. Third-party vendor assessment.
- [ ] 7.20. PKI migration.
- [ ] 7.21. TLS and SSH migration.
- [ ] 7.22. Legacy system migration.
- [ ] 7.23. Hybrid coexistence strategies.
- [ ] 7.24. Interoperability and performance.
- [ ] 7.25. Migration rollback strategies.
- [ ] 7.26. Auditing, validation, and compliance.
- [ ] 7.27. Enterprise post-quantum transition planning.

### Deliverables

- Regulatory framework comparison.
- Quantum risk assessment methodology.
- Cryptographic discovery tools.
- Cryptographic inventory and CBOM generation.
- Crypto-agile software architecture.
- Enterprise migration strategy.

### Resources

- [Migration documentation](docs/migration/)
- [Architecture documentation](docs/architecture/)
- [Discovery implementations](src/cryptography_lab/discovery/)
- [Crypto-agility implementations](src/cryptography_lab/crypto_agility/)
- [Official references](REFERENCES.md)

---

## Phase 8 - Quantum-Ready Cloud and DevSecOps

- [ ] 8.1. Quantum-ready cloud architectures.
- [ ] 8.2. AWS cryptographic services.
- [ ] 8.3. Azure cryptographic services.
- [ ] 8.4. Cloud KMS and HSM assessment.
- [ ] 8.5. OpenSSL post-quantum support.
- [ ] 8.6. Hybrid TLS in web servers.
- [ ] 8.7. Hybrid TLS in proxies and load balancers.
- [ ] 8.8. Kubernetes cryptographic infrastructure.
- [ ] 8.9. Kubernetes API Server and etcd.
- [ ] 8.10. Cert-manager and PKI.
- [ ] 8.11. Ingress controllers and Gateway API.
- [ ] 8.12. Service mesh and mutual TLS.
- [ ] 8.13. Secrets management and Vault.
- [ ] 8.14. OCI image and artifact signing.
- [ ] 8.15. Software supply chain security.
- [ ] 8.16. SBOM and CBOM in CI/CD pipelines.
- [ ] 8.17. Cryptographic policy as code.
- [ ] 8.18. Terraform and reproducible deployments.
- [ ] 8.19. GitOps and progressive migration.
- [ ] 8.20. Cryptographic observability.
- [ ] 8.21. Performance and scalability testing.
- [ ] 8.22. Automated cryptographic auditing.

### Deliverables

- Hybrid TLS infrastructure.
- Quantum-ready Kubernetes laboratory.
- Infrastructure as Code deployments.
- Cryptographic CI/CD security controls.
- Automated CBOM generation.
- Cryptographic monitoring and auditing.

### Resources

- [Infrastructure](infrastructure/)
- [Kubernetes laboratory](labs/kubernetes/)
- [Cloud laboratory](labs/cloud/)
- [Migration laboratory](labs/migration/)

---

## Phase 9 - Professional Portfolio Projects

### 9.1. Cryptographic Discovery Scanner

- [ ] Requirements and architecture.
- [ ] Source code analysis.
- [ ] Dependency analysis.
- [ ] Certificate discovery.
- [ ] Cryptographic configuration detection.
- [ ] Quantum vulnerability classification.
- [ ] Reporting and documentation.

[Project directory](projects/cryptographic-discovery/)

### 9.2. CBOM Generator

- [ ] Cryptographic asset data model.
- [ ] CycloneDX integration.
- [ ] Cryptographic dependency relationships.
- [ ] Quantum vulnerability assessment.
- [ ] CI/CD integration.
- [ ] Reporting and documentation.

[Project directory](projects/cbom-generator/)

### 9.3. Crypto-Agility Framework

- [ ] Architecture and design patterns.
- [ ] Cryptographic provider abstraction.
- [ ] Algorithm selection policies.
- [ ] Classical provider integration.
- [ ] Post-quantum provider integration.
- [ ] Hybrid cryptographic support.
- [ ] Testing and documentation.

[Project directory](projects/crypto-agility/)

### 9.4. Post-Quantum TLS Laboratory

- [ ] Laboratory architecture.
- [ ] Classical TLS deployment.
- [ ] Hybrid TLS deployment.
- [ ] Protocol analysis.
- [ ] Interoperability testing.
- [ ] Performance benchmarking.
- [ ] Technical documentation.

[Project directory](projects/post-quantum-tls/)

### 9.5. Quantum-Ready Kubernetes

- [ ] Kubernetes architecture.
- [ ] Cryptographic inventory.
- [ ] PKI and certificate management.
- [ ] Hybrid TLS experiments.
- [ ] Cryptographic policy enforcement.
- [ ] CI/CD and GitOps integration.
- [ ] Observability and monitoring.
- [ ] Technical documentation.

[Project directory](projects/quantum-ready-kubernetes/)

### 9.6. Enterprise PQC Migration

- [ ] Enterprise architecture definition.
- [ ] Asset and data classification.
- [ ] Cryptographic discovery.
- [ ] Cryptographic inventory and CBOM.
- [ ] Quantum risk assessment.
- [ ] Regulatory requirements analysis.
- [ ] Migration prioritization.
- [ ] Target architecture.
- [ ] Crypto-agility strategy.
- [ ] Hybrid deployment strategy.
- [ ] Migration implementation.
- [ ] Validation and interoperability testing.
- [ ] Rollback strategy.
- [ ] Continuous monitoring.
- [ ] Final technical report.

[Project directory](projects/enterprise-pqc-migration/)

---

## Estimated Learning Effort

| Phase | Estimated Hours |
|---|---:|
| Mathematical Foundations | 90 |
| Classical Cryptography | 100 |
| Applied Cryptography and Protocols | 55 |
| Quantum Computing | 45 |
| Post-Quantum Mathematical Foundations | 90 |
| Post-Quantum Cryptographic Algorithms | 100 |
| Migration and Crypto-Agility | 60 |
| Cloud and DevSecOps | 65 |
| Professional Portfolio Projects | 95 |
| **Total** | **700** |

These estimates are indicative and may be adjusted
according to previous experience, learning progress,
and the complexity of practical implementations.

## Roadmap Maintenance

This roadmap is a living document.

It must be updated as learning units are completed,
standards evolve, and new cryptographic technologies
become relevant.

Changes to the curriculum should be documented
through Git version control.

## References

See [REFERENCES.md](REFERENCES.md).
