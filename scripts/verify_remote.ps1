# Verify remote R2 objects against a published manifest (operator machine).
param(
    [Parameter(Mandatory=$true)][string]$Bucket,
    [Parameter(Mandatory=$true)][string]$Version
)
$ErrorActionPreference = "Stop"
$tmp = Join-Path $env:TEMP ("u63ii-verify-" + [guid]::NewGuid().ToString("N").Substring(0,8))
New-Item -ItemType Directory -Force -Path $tmp | Out-Null
$manifestPath = Join-Path $tmp "manifest.json"
wrangler r2 object get "$Bucket/releases/$Version/manifest.json" --remote --file $manifestPath
if ($LASTEXITCODE -ne 0) { Write-Error "Could not fetch remote manifest."; exit 1 }
python "$PSScriptRoot\..\tools\verify_bundle.py" --manifest $manifestPath --dest $tmp --verbose
$code = $LASTEXITCODE
Remove-Item $tmp -Recurse -Force
exit $code
