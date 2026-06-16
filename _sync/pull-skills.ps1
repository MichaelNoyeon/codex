$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $repo

if (-not (Test-Path -LiteralPath ".git")) {
  throw "This folder is not a Git repository yet. Clone the remote repository to D:\Codex\skills or run setup-remote.ps1 first."
}

$remote = git remote get-url origin 2>$null
if ($LASTEXITCODE -ne 0 -or -not $remote) {
  throw "No remote is configured. Run .\_sync\setup-remote.ps1 first."
}

git pull --rebase origin main
