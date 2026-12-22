# Upload every staged evidence file as an individual immutable R2 object.
# Usage: .\upload_public_release.ps1 -EvidenceDir <dir> -Prefix releases/1.1.0/evidence
param(
    [Parameter(Mandatory=$true)][string]$EvidenceDir,
    [string]$Prefix = "releases/1.1.0/evidence",
    [string]$Bucket = "unity-63-ii-public",
    [string]$LogFile = ".\upload_log.csv"
)
$ErrorActionPreference = "Continue"
$ct = @{
  ".json" = "application/json";
  ".jsonl" = "application/jsonl";
  ".md" = "text/markdown; charset=utf-8";
  ".txt" = "text/plain; charset=utf-8";
  ".csv" = "text/csv; charset=utf-8";
  ".xml" = "application/xml";
  ".pdf" = "application/pdf";
  ".zip" = "application/zip";
  ".yaml" = "text/yaml";
  ".yml" = "text/yaml";
  ".html" = "text/html; charset=utf-8";
  ".mmd" = "text/plain; charset=utf-8";
  ".cs" = "text/plain; charset=utf-8";
}
$cache = "public, max-age=31536000, immutable"
$root = (Resolve-Path $EvidenceDir).Path
$files = Get-ChildItem $root -Recurse -File
"total files to upload: " + $files.Count
Set-Content -LiteralPath $LogFile -Value "path,bytes,exit"
$n = 0; $fail = 0
start-stopwatch | Out-Null
foreach ($f in $files) {
    $rel = $f.FullName.Substring($root.Length + 1).Replace("\", "/")
    $ext = [IO.Path]::GetExtension($f.Name).ToLower()
    $type = $ct[$ext]; if (-not $type) { $type = "application/octet-stream" }
    wrangler r2 object put "$Bucket/$Prefix/$rel" --remote --file $f.FullName --content-type $type --cache-control $cache 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) { $fail++; Add-Content -LiteralPath $LogFile -Value "$rel,FAILED,$LASTEXITCODE"; Write-Host "FAILED: $rel" }
    $n++
    if ($n % 50 -eq 0) { Write-Host "progress: $n / " + $files.Count + " (failures: $fail)" }
}
$sw = [Diagnostics.Stopwatch]::StartNew()
"DONE. uploaded=$n failed=$fail log=$LogFile"