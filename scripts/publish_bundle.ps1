# Publish a new bundle version to Cloudflare R2 (operator machine only).
# Generates the manifest from the real staged files, uploads immutable versioned
# objects, then updates the stable channel pointer. Never overwrites a published version.
param(
    [Parameter(Mandatory=$true)][string]$Staging,
    [Parameter(Mandatory=$true)][string]$Version,
    [string]$Bucket = "unity-63-ii-public",
    [string]$BaseUrl = "PENDING-PUBLIC-BASE-URL"
)
$ErrorActionPreference = "Stop"
$repo = Resolve-Path "$PSScriptRoot\.."
$stagingFull = (Resolve-Path $Staging).Path

# 1. Refuse to overwrite an existing published version.
wrangler r2 object get "$Bucket/releases/$Version/manifest.json" --remote 2>$null | Out-Null
if ($LASTEXITCODE -eq 0) { Write-Error "Version $Version already exists in $Bucket. Choose a new version."; exit 1 }

# 2. Generate manifest + checksums from the real staged files.
$manifestOut = Join-Path $repo ("manifest\generated\" + $Version)
New-Item -ItemType Directory -Force -Path $manifestOut | Out-Null
python "$repo\scripts\generate_manifest.py" --staging $stagingFull --out $manifestOut --version $Version --base-url "$BaseUrl/releases/$Version"
if ($LASTEXITCODE -ne 0) { Write-Error "Manifest generation failed."; exit $LASTEXITCODE }

# 3. Upload every staged file to immutable versioned paths.
Get-ChildItem $stagingFull -Recurse -File | ForEach-Object {
    $rel = $_.FullName.Substring($stagingFull.Length + 1).Replace("\", "/")
    Write-Host "Uploading $rel"
    wrangler r2 object put "$Bucket/releases/$Version/$rel" --remote --file $_.FullName
    if ($LASTEXITCODE -ne 0) { Write-Error "Upload failed: $rel"; exit $LASTEXITCODE }
}

# 4. Upload manifest and checksums at the version root.
wrangler r2 object put "$Bucket/releases/$Version/manifest.json" --remote --file (Join-Path $manifestOut "bundle-manifest.json")
wrangler r2 object put "$Bucket/releases/$Version/SHA256SUMS" --remote --file (Join-Path $manifestOut "SHA256SUMS")

# 5. Update the stable channel pointer.
$pointer = @{ version = $Version; manifest = "$BaseUrl/releases/$Version/manifest.json"; released_at = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ") } | ConvertTo-Json
$ptrFile = Join-Path $env:TEMP ("stable-" + [guid]::NewGuid().ToString("N") + ".json")
$pointer | Set-Content -LiteralPath $ptrFile -Encoding utf8
wrangler r2 object put "$Bucket/channels/stable.json" --remote --file $ptrFile
Remove-Item $ptrFile -Force

Write-Host "Published $Version to $Bucket. Verify with scripts\verify_remote.ps1 -Bucket $Bucket -Version $Version"
