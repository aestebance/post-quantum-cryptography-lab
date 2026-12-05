
# Post-Quantum Cryptography Lab

A comprehensive, hands-on learning and research project focused on cryptographic foundations, post-quantum cryptography, crypto-agility, and enterprise cryptographic migration.

## Objectives

- Understand the mathematical foundations of cryptography.
- Implement classical cryptographic algorithms from scratch.
- Understand quantum computing and its impact on cryptography.
- Study standardized post-quantum cryptographic algorithms.
- Design crypto-agile software architectures.
- Develop cryptographic discovery and inventory tools.
- Design enterprise post-quantum migration strategies.
- Integrate post-quantum cryptography into Cloud, Kubernetes, and DevSecOps environments.

## Learning Roadmap

| Phase | Subject | Status |
|---|---|---|
| 0 | [Project Setup](ROADMAP.md#phase-0---project-setup) | Completed |
| 1 | [Mathematical Foundations](ROADMAP.md#phase-1---mathematical-foundations) | In Progress |
| 2 | [Classical Cryptography](ROADMAP.md#phase-2---classical-cryptography) | Pending |
| 3 | [Applied Cryptography and Protocols](ROADMAP.md#phase-3---applied-cryptography-and-protocols) | Pending |
| 4 | [Quantum Computing](ROADMAP.md#phase-4---quantum-computing) | Pending |
| 5 | [Post-Quantum Mathematical Foundations](ROADMAP.md#phase-5---post-quantum-mathematical-foundations) | Pending |
| 6 | [Post-Quantum Cryptographic Algorithms](ROADMAP.md#phase-6---post-quantum-cryptographic-algorithms) | Pending |
| 7 | [Post-Quantum Migration and Crypto-Agility](ROADMAP.md#phase-7---post-quantum-migration-and-crypto-agility) | Pending |
| 8 | [Quantum-Ready Cloud and DevSecOps](ROADMAP.md#phase-8---quantum-ready-cloud-and-devsecops) | Pending |
| 9 | [Professional Portfolio Projects](ROADMAP.md#phase-9---professional-portfolio-projects) | Pending |

See the [complete learning roadmap](ROADMAP.md) for the detailed curriculum and progress tracking.

## Learning Methodology

Each learning unit follows a structured methodology:

1. Theoretical foundations.
2. Mathematical definitions and proofs.
3. Manual exercises.
4. Python implementation.
5. Code review.
6. Unit testing and edge cases.
7. Computational complexity analysis.
8. Performance benchmarking, where applicable.
9. Real-world cryptographic applications.
10. Technical documentation.
11. Version control.

## Repository Structure

| Directory | Purpose |
|---|---|
| `src/` | Educational cryptographic implementations |
| `tests/` | Unit and integration tests |
| `docs/` | Technical notes and mathematical proofs |
| `benchmarks/` | Performance and complexity analysis |
| `labs/` | Practical security laboratories |
| `infrastructure/` | Cloud and infrastructure definitions |
| `projects/` | Professional portfolio projects |
| `examples/` | Usage examples |
| `scripts/` | Automation and utility scripts |

## Reference Frameworks

The project studies standards and recommendations from:

- NIST — National Institute of Standards and Technology.
- CCN — Centro Criptológico Nacional.
- NSA — National Security Agency.
- ENISA — European Union Agency for Cybersecurity.
- IETF — Internet Engineering Task Force.
- European Union.

See [REFERENCES.md](REFERENCES.md) for the complete reference inventory.

## Getting Started

### Requirements

- Python 3.13 or later.
- Git.
- A Python virtual environment.

### Installation on Windows

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Running Tests

```powershell
python -m pytest -v
```

### Code Quality

```powershell
ruff check .
```

## Professional Focus

This project is oriented towards the following technical roles:

- Post-Quantum Cryptography Engineer.
- PQC Migration Architect.
- Cryptographic Security Engineer.
- Crypto-Agility Architect.
- Cloud Security Architect.
- DevSecOps Engineer specializing in cryptography.

## Security Disclaimer

Cryptographic implementations developed from scratch
in this repository are intended for educational and
research purposes.

They have not been independently audited and must not
be used to protect production systems or sensitive data.

Production environments must use appropriately
validated and maintained cryptographic libraries.
