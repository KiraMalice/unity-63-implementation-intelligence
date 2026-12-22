# Validate the GitHub knowledge base on Windows. No external bundle download is needed.
param(
    [switch]$SkipVerification
)
$ErrorActionPreference = "Stop"
$repo = (Resolve-Path "$PSScriptRoot\..").Path
$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $py) { Write-Error "Python 3.8+ not found."; exit 1 }

if (-not $SkipVerification) {
    & $py.Source "$repo\tools\verify_knowledgebase.py"
    if ($LASTEXITCODE -ne 0) { Write-Error "Knowledge-base verification failed."; exit $LASTEXITCODE }
}
Write-Host "Unity 6.3 Implementation Intelligence is ready at $repo\knowledgebase"
Write-Host "Search: python tools\search_knowledgebase.py --query <terms>"
