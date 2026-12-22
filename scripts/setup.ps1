# Setup for a receiving computer (Windows).
# Downloads and verifies the current evidence bundle using Python standard-library tools.
param(
    [string]$Dest = "$PSScriptRoot\..\evidence",
    [string]$Manifest = "https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json"
)
$ErrorActionPreference = "Stop"
$repo = (Resolve-Path "$PSScriptRoot\..").Path
$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $py) { Write-Error "Python 3 not found. Install Python 3.8+ and retry."; exit 1 }

& $py.Source "$repo\tools\download_bundle.py" --manifest $Manifest --dest $Dest
if ($LASTEXITCODE -ne 0) { Write-Error "Download failed."; exit $LASTEXITCODE }

& $py.Source "$repo\tools\verify_bundle.py" --manifest $Manifest --dest $Dest
if ($LASTEXITCODE -ne 0) { Write-Error "Verification failed."; exit $LASTEXITCODE }

Write-Host "Bundle ready at $Dest."
Write-Host "Search it with: python tools\search_knowledgebase.py --root $Dest\releases\1.1.0 --query <terms>"