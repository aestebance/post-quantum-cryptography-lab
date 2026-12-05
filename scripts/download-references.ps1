
$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

$documents = [ordered]@{
    "docs/references/ccn/CCN-002.pdf" = "https://www.ccn-cert.cni.es/es/informes/informes-de-buenas-practicas-bp/7476-ccn-cert-bp-37-transicionpqc/file.html"

    "docs/references/nsa/NSA-001.pdf" = "https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF"

    "docs/references/nsa/NSA-002.pdf" = "https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF"

    "docs/references/nsa/NSA-003.pdf" = "https://media.defense.gov/2026/Nov/04/2004022835/-1/-1/0/POST_QUANTUM_QUESTIONS_TO_ASK_YOUR_VENDORS.PDF"

    "docs/references/nsa/NSA-004.pdf" = "https://media.defense.gov/2023/Aug/21/2003284212/-1/-1/0/CSI-QUANTUM-READINESS.PDF"

    "docs/references/nist/NIST-001.pdf" = "https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf"

    "docs/references/nist/NIST-005.pdf" = "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-227.pdf"

    "docs/references/nist/NIST-006.pdf" = "https://doi.org/10.6028/NIST.CSWP.39-upd1"
}

foreach ($document in $documents.GetEnumerator()) {
    $path = $document.Key
    $url = $document.Value
    $temp = "$path.tmp"

    if (Test-Path $path) {
        Write-Host "[SKIP] $path" -ForegroundColor Yellow
        continue
    }

    try {
        Write-Host "[DOWNLOADING] $path" -ForegroundColor Cyan

        curl.exe `
    --location `
    --fail `
    --silent `
    --show-error `
    --max-time 120 `
    --user-agent "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36" `
    --output $temp `
    $url

if ($LASTEXITCODE -ne 0) {
    throw "Download failed with exit code $LASTEXITCODE"
}

        # Validate PDF header
        $stream = [System.IO.File]::OpenRead(
            (Resolve-Path $temp).Path
        )

        try {
            $header = New-Object byte[] 5
            $read = $stream.Read($header, 0, 5)
        }
        finally {
            $stream.Dispose()
        }

        $signature = [System.Text.Encoding]::ASCII.GetString($header)

        if ($read -ne 5 -or $signature -ne "%PDF-") {
            throw "Downloaded file is not a valid PDF"
        }

        Move-Item -Path $temp -Destination $path

        Write-Host "[OK] $path" -ForegroundColor Green
    }
    catch {
        Write-Host "[ERROR] $path" -ForegroundColor Red
        Write-Host $_.Exception.Message

        if (Test-Path $temp) {
            Remove-Item $temp -Force
        }
    }
}

# Generate inventory and SHA-256 checksums

Get-ChildItem docs/references -Recurse -Filter *.pdf |
    Sort-Object FullName |
    ForEach-Object {
        $hash = Get-FileHash $_.FullName -Algorithm SHA256

        $relativePath = $_.FullName.Substring($root.Length + 1)
        $relativePath = $relativePath.Replace('\', '/')

        "$($hash.Hash.ToLower())  $relativePath"
    } |
    Set-Content docs/references/SHA256SUMS -Encoding ascii

# Check expected documents

$expected = [ordered]@{
    "ccn"  = @("CCN-001", "CCN-002")
    "nsa"  = @("NSA-001", "NSA-002", "NSA-003", "NSA-004")
    "nist" = @("NIST-001", "NIST-002", "NIST-003", "NIST-004", "NIST-005", "NIST-006")
    "eu"   = @("EU-001", "EU-002")
}

Write-Host ""
Write-Host "DOCUMENT INVENTORY" -ForegroundColor Cyan

$total = 0
$downloaded = 0

foreach ($group in $expected.GetEnumerator()) {
    foreach ($id in $group.Value) {
        $total++
        $path = "docs/references/$($group.Key)/$id.pdf"

        if (Test-Path $path) {
            $downloaded++
            Write-Host "[OK]      $path" -ForegroundColor Green
        }
        else {
            Write-Host "[MISSING] $path" -ForegroundColor Red
        }
    }
}

Write-Host ""
Write-Host "Downloaded: $downloaded / $total"
