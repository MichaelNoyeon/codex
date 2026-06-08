param(
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$packageRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$codexRoot = Join-Path $env:USERPROFILE ".codex"
$agentsRoot = Join-Path $env:USERPROFILE ".agents"
$codexSkills = Join-Path $codexRoot "skills"
$agentsSkills = Join-Path $agentsRoot "skills"
$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$backupRoot = Join-Path ([Environment]::GetFolderPath("Desktop")) "Codex-Skills-Backup-$timestamp"

function Copy-DirectoryContents {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Source,

        [Parameter(Mandatory = $true)]
        [string]$Destination
    )

    New-Item -ItemType Directory -Path $Destination -Force | Out-Null
    Get-ChildItem -LiteralPath $Source -Force | ForEach-Object {
        Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $Destination $_.Name) -Recurse -Force
    }
}

Write-Host "Noyeon Codex Skills import package: $packageRoot"
Write-Host "Backup folder: $backupRoot"

if ($DryRun) {
    Write-Host "Dry run only. No files will be copied."
    Write-Host "Codex skills source: $(Join-Path $packageRoot 'codex-user-skills')"
    Write-Host "Agents skills source: $(Join-Path $packageRoot 'agents-skills')"
    exit 0
}

New-Item -ItemType Directory -Path $backupRoot -Force | Out-Null

if (Test-Path -LiteralPath $codexSkills) {
    Copy-Item -LiteralPath $codexSkills -Destination (Join-Path $backupRoot "codex-skills") -Recurse -Force
}

if (Test-Path -LiteralPath $agentsSkills) {
    Copy-Item -LiteralPath $agentsSkills -Destination (Join-Path $backupRoot "agents-skills") -Recurse -Force
}

New-Item -ItemType Directory -Path $codexRoot -Force | Out-Null
New-Item -ItemType Directory -Path $agentsRoot -Force | Out-Null

Copy-DirectoryContents -Source (Join-Path $packageRoot "codex-user-skills") -Destination $codexSkills
Copy-DirectoryContents -Source (Join-Path $packageRoot "agents-skills") -Destination $agentsSkills

Write-Host ""
Write-Host "Import completed."
Write-Host "Original skills backup: $backupRoot"
Write-Host "Please restart Codex."
