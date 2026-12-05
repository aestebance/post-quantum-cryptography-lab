
$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

# ==========================================
# Project configuration
# ==========================================

$projectName = "post-quantum-cryptography-lab"
$packagePath = "src/cryptography_lab"

Write-Host "Initializing $projectName" -ForegroundColor Cyan

# ==========================================
# Python packages
# ==========================================

$modules = @(
    "foundations",
    "algebra",
    "symmetric",
    "asymmetric",
    "ecc",
    "hashing",
    "signatures",
    "bitcoin",
    "pki",
    "protocols",
    "hybrid",
    "crypto_agility",
    "discovery",
    "post_quantum",
    "post_quantum/lattices",
    "post_quantum/learning_with_errors",
    "post_quantum/ml_kem",
    "post_quantum/ml_dsa",
    "post_quantum/slh_dsa"
)

function New-ProjectDirectory {
    param([string]$Path)

    if (!(Test-Path $Path)) {
        New-Item -ItemType Directory -Force -Path $Path | Out-Null
        Write-Host "[DIR]  $Path" -ForegroundColor Green
    }
}

function New-ProjectFile {
    param(
        [string]$Path,
        [string]$Content = ""
    )

    if (!(Test-Path $Path)) {
        Set-Content -Path $Path -Value $Content -Encoding utf8
        Write-Host "[FILE] $Path" -ForegroundColor Green
    }
}

New-ProjectDirectory $packagePath
New-ProjectFile "$packagePath/__init__.py"

foreach ($module in $modules) {
    $path = "$packagePath/$module"

    New-ProjectDirectory $path
    New-ProjectFile "$path/__init__.py"

    New-ProjectDirectory "tests/$module"
}

# ==========================================
# Documentation
# ==========================================

$documentation = @(
    "docs/references/ccn",
    "docs/references/nsa",
    "docs/references/nist",
    "docs/references/enisa",
    "docs/references/ietf",
    "docs/references/eu",
    "docs/mathematics",
    "docs/classical-cryptography",
    "docs/post-quantum-cryptography",
    "docs/quantum-computing",
    "docs/protocols",
    "docs/architecture",
    "docs/migration",
    "docs/decisions"
)

# ==========================================
# Benchmarks
# ==========================================

$benchmarks = @(
    "benchmarks/foundations",
    "benchmarks/asymmetric",
    "benchmarks/symmetric",
    "benchmarks/ecc",
    "benchmarks/hashing",
    "benchmarks/signatures",
    "benchmarks/post_quantum",
    "benchmarks/protocols"
)

# ==========================================
# Applied cryptography labs
# ==========================================

$labs = @(
    "labs/openssl",
    "labs/tls",
    "labs/ssh",
    "labs/pki",
    "labs/kubernetes",
    "labs/cloud",
    "labs/migration"
)

# ==========================================
# Infrastructure as Code
# ==========================================

$infrastructure = @(
    "infrastructure/docker",
    "infrastructure/kubernetes",
    "infrastructure/terraform",
    "infrastructure/pipelines"
)

# ==========================================
# Professional portfolio projects
# ==========================================

$projects = @(
    "projects/cryptographic-discovery",
    "projects/cbom-generator",
    "projects/crypto-agility",
    "projects/post-quantum-tls",
    "projects/quantum-ready-kubernetes",
    "projects/enterprise-pqc-migration"
)

# ==========================================
# Create directories
# ==========================================

$directories = $documentation +
               $benchmarks +
               $labs +
               $infrastructure +
               $projects +
               @("examples", "scripts", ".github/workflows")

foreach ($directory in $directories) {
    New-ProjectDirectory $directory
}

# ==========================================
# Preserve empty directories in Git
# ==========================================

$trackedDirectories = @(
    "tests",
    "docs",
    "benchmarks",
    "labs",
    "infrastructure",
    "projects",
    "examples",
    "scripts",
    ".github"
)

foreach ($directory in $trackedDirectories) {
    Get-ChildItem -Path $directory -Directory -Recurse |
        ForEach-Object {
            $children = Get-ChildItem -LiteralPath $_.FullName -Force

            if (@($children).Count -eq 0) {
                New-ProjectFile "$($_.FullName)/.gitkeep"
            }
        }

    if (@(Get-ChildItem -Path $directory -Force).Count -eq 0) {
        New-ProjectFile "$directory/.gitkeep"
    }
}

# ==========================================
# .gitignore
# ==========================================

$gitignore = @'
# Python
__pycache__/
*.py[cod]
*.egg-info/
build/
dist/

# Virtual environments
.venv/
venv/

# Testing
.pytest_cache/
.coverage
.coverage.*
htmlcov/

# Static analysis
.ruff_cache/
.mypy_cache/

# IDE
.idea/
.vscode/

# Operating systems
.DS_Store
Thumbs.db

# Environment variables
.env
.env.*
!.env.example

# Cryptographic secrets
*.key
*.pem
*.p12
*.pfx
*.jks
*.keystore
secrets/

# External reference documents
docs/references/**/*.pdf

# Terraform
.terraform/
*.tfstate
*.tfstate.*
*.tfvars
crash.log
'@

New-ProjectFile ".gitignore" $gitignore

# ==========================================
# pyproject.toml
# ==========================================

$pyproject = @'
[build-system]
requires = ["setuptools>=75"]
build-backend = "setuptools.build_meta"

[project]
name = "post-quantum-cryptography-lab"
version = "0.1.0"
description = "Post-quantum cryptography engineering and migration laboratory"
readme = "README.md"
requires-python = ">=3.13"
dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-cov>=6.0",
    "ruff>=0.9"
]

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v"

[tool.ruff]
line-length = 100
target-version = "py313"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]
'@

New-ProjectFile "pyproject.toml" $pyproject

# ==========================================
# Project documentation
# ==========================================

$readme = @'
# Post-Quantum Cryptography Lab

An educational and engineering-oriented laboratory focused on
cryptography, post-quantum security, cryptographic agility and
enterprise migration strategies.

## Objectives

- Mathematical foundations of cryptography.
- Classical and post-quantum cryptographic algorithms.
- Computational complexity and security assumptions.
- Cryptographic discovery and inventory.
- Post-quantum cloud and Kubernetes architectures.
- DevSecOps integration.
- Enterprise cryptographic migration.

## Reference frameworks

- CCN
- NSA CNSA 2.0
- NIST
- ENISA
- European Union
- IETF

## Documentation

- [Learning roadmap](ROADMAP.md)
- [Official references](REFERENCES.md)

## Disclaimer

Cryptographic implementations developed from scratch are intended
exclusively for educational and research purposes and must not
be used in production environments.
'@

New-ProjectFile "README.md" $readme

$roadmap = @'
# Learning Roadmap

- [ ] Phase 0 - Official migration roadmaps and standards
- [ ] Phase 1 - Mathematical foundations
- [ ] Phase 2 - Classical cryptography
- [ ] Phase 3 - Applied cryptography and PKI
- [ ] Phase 4 - Quantum computing fundamentals
- [ ] Phase 5 - Post-quantum cryptography
- [ ] Phase 6 - Cryptographic discovery and migration
- [ ] Phase 7 - Cloud and DevSecOps engineering
- [ ] Phase 8 - Professional portfolio projects
'@

New-ProjectFile "ROADMAP.md" $roadmap

$references = @'
# Official References

## CCN

- https://www.ccn.cni.es/

## NSA

- https://www.nsa.gov/

## NIST

- [Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [FIPS 203 - ML-KEM](https://doi.org/10.6028/NIST.FIPS.203)
- [FIPS 204 - ML-DSA](https://doi.org/10.6028/NIST.FIPS.204)
- [FIPS 205 - SLH-DSA](https://doi.org/10.6028/NIST.FIPS.205)

## ENISA

- https://www.enisa.europa.eu/

## IETF

- https://datatracker.ietf.org/

## Engineering resources

- [Open Quantum Safe](https://openquantumsafe.org/)
- [OpenSSL](https://docs.openssl.org/)
- [CycloneDX](https://cyclonedx.org/)
'@

New-ProjectFile "REFERENCES.md" $references

# ==========================================
# Initial documentation files
# ==========================================

New-ProjectFile "docs/migration/01-ccn-migration-roadmap.md" "# CCN Migration Roadmap"
New-ProjectFile "docs/migration/02-nsa-cnsa-2.0.md" "# NSA CNSA 2.0"
New-ProjectFile "docs/migration/03-migration-framework-comparison.md" "# Migration Framework Comparison"
New-ProjectFile "docs/mathematics/01-modular-arithmetic.md" "# Modular Arithmetic"

# ==========================================
# Completed
# ==========================================

Write-Host ""
Write-Host "Project initialized successfully." -ForegroundColor Cyan
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  py -3.13 -m venv .venv"
Write-Host "  .\.venv\Scripts\Activate.ps1"
Write-Host '  python -m pip install -e ".[dev]"'
Write-Host "  git add ."
Write-Host '  git commit -m "chore: initialize PQC laboratory"'
Write-Host "  git push -u origin main"
