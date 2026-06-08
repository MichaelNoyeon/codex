# Noyeon Codex Skills

This repository stores the cleaned Codex skill set for Noyeon workflows.

## Contents

- `codex-user-skills/`: skills installed under `%USERPROFILE%\.codex\skills`
- `agents-skills/`: skills installed under `%USERPROFILE%\.agents\skills`
- `skills-manifest.csv`: exported skill list
- `Import-Skills.ps1`: import script for another Windows computer

## Install On Another Windows Computer

Open PowerShell in this repository folder and run:

```powershell
powershell -ExecutionPolicy Bypass -File .\Import-Skills.ps1
```

The script will:

1. Back up existing skills to Desktop.
2. Copy `codex-user-skills` into `%USERPROFILE%\.codex\skills`.
3. Copy `agents-skills` into `%USERPROFILE%\.agents\skills`.

Restart Codex after importing.

## Sync Work Between Computers

This repository synchronizes project memory, skills, and working rules. It does
not synchronize raw local Codex threads or authentication files.

At the start of work on each computer, run:

```powershell
powershell -ExecutionPolicy Bypass -File .\Sync-From-GitHub.ps1
```

Then ask Codex to read:

- `AGENTS.md`
- `WORKLOG.md`

At the end of important work:

1. Ask Codex to update `WORKLOG.md`.
2. Publish the updated record:

```powershell
powershell -ExecutionPolicy Bypass -File .\Publish-Worklog.ps1 -Message "Update project progress"
```

## Notes

- System skills under `.codex\skills\.system` are not included.
- Backup files created during local cleanup are not included.
- Plugin cache is not included because it should be managed by Codex plugins.
- Raw threads, credentials, API keys, and customer-sensitive data must not be committed.
