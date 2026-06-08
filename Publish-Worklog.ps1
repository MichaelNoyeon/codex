param(
    [string]$Message = "Update Codex worklog"
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $repoRoot

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "Git is not installed or is not available in PATH."
}

git add -- "WORKLOG.md"
if ($LASTEXITCODE -ne 0) {
    throw "Unable to stage WORKLOG.md."
}

git diff --cached --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "WORKLOG.md has no new changes." -ForegroundColor Yellow
    exit 0
}

git commit -m $Message
if ($LASTEXITCODE -ne 0) {
    throw "Git commit failed."
}

git pull --rebase
if ($LASTEXITCODE -ne 0) {
    throw "Git pull failed. Resolve the issue before publishing."
}

git push
if ($LASTEXITCODE -ne 0) {
    throw "Git push failed. Check the network and GitHub login."
}

Write-Host "WORKLOG.md was published to GitHub." -ForegroundColor Green
