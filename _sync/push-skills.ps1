$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $repo

if (-not (Test-Path -LiteralPath ".git")) {
  git init
  git branch -M main
}

$remote = git remote get-url origin 2>$null
$hasRemote = ($LASTEXITCODE -eq 0 -and $remote)

git add -A
$changes = git status --porcelain
if ($changes) {
  $message = "sync skills " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
  git commit -m $message
} else {
  Write-Host "No local skill changes to commit."
}

if ($hasRemote) {
  git pull --rebase origin main
  git push -u origin main
} else {
  Write-Host "No remote is configured. Run .\_sync\setup-remote.ps1 first."
}
