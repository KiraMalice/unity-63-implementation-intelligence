# Setup for a receiving computer (Windows).
# Downloads and verifies the evidence bundle using only Python stdlib tools.
param(
    [string]$Dest = "$PSScriptRoot\..\evidence",
    [string]$Manifest = "$PSScriptRoot\..\manifest\bundle-manifest.json"
)
$ErrorActionPreference = "Stop"
$repo = Resolve-Path "$PSScriptRoot\.."
$py = (Get-Command python -ErrorAction SilentlyContinue) ?? (Get-Command python3 -ErrorAction SilentlyContinue)
if (-not $py) { Write-Error "Python 3 not found. Install Python 3.8+ and retry."; exit 1 }

& $py.Source "$repo\tools\download_bundle.py" --manifest $Manifest --dest $Dest
if ($LASTEXITCODE -ne 0) { Write-Error "Download failed."; exit $LASTEXITCODE }

& $py.Source "$repo\tools\verify_bundle.py" --manifest $Manifest --dest $Dest
if ($LASTEXITCODE -ne 0) { Write-Error "Verification failed."; exit $LASTEXITCODE }

Write-Host "Bundle ready at $Dest."
Write-Host "Search it with: python tools\search_evidence.py --root $Dest --query <terms>"
