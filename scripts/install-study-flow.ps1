$ErrorActionPreference = "Stop"

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$source = Join-Path $repoRoot "leetcode-study-flow"
$targetRoot = Join-Path $HOME ".codex\skills"
$target = Join-Path $targetRoot "leetcode-study-flow"

if (-not (Test-Path -LiteralPath $source)) {
    throw "Cannot find leetcode-study-flow in repository root: $source"
}

New-Item -ItemType Directory -Force -Path $targetRoot | Out-Null

if (Test-Path -LiteralPath $target) {
    $timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
    $backup = "$target.backup-$timestamp"
    Move-Item -LiteralPath $target -Destination $backup
    Write-Host "Existing skill backed up to: $backup"
}

Copy-Item -LiteralPath $source -Destination $target -Recurse

Write-Host "Installed leetcode-study-flow to: $target"
Write-Host "Restart Codex or start a new session, then use: `$leetcode-study-flow"
