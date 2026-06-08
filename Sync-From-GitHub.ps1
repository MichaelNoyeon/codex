$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $repoRoot

Write-Host "Syncing the latest files from GitHub..." -ForegroundColor Cyan

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "Git is not installed or is not available in PATH."
}

if (-not (Test-Path ".git")) {
    throw "This folder is not a Git repository. Clone the repository first."
}

$changes = git status --porcelain
if ($LASTEXITCODE -ne 0) {
    throw "Unable to read Git status."
}

if ($changes) {
    throw "Local changes were found. Commit or discard them before syncing."
}

git pull --rebase
if ($LASTEXITCODE -ne 0) {
    throw "Git pull failed. Check the network, GitHub login, or local branch."
}

Write-Host "Importing Codex skills..." -ForegroundColor Cyan
& powershell -ExecutionPolicy Bypass -File (Join-Path $repoRoot "Import-Skills.ps1")
if ($LASTEXITCODE -ne 0) {
    throw "Skill import failed."
}

Write-Host ""
Write-Host "Sync completed. Restart Codex, then ask it to read:" -ForegroundColor Green
Write-Host "  $repoRoot\AGENTS.md"
Write-Host "  $repoRoot\WORKLOG.md"
