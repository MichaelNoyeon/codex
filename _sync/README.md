# Codex Skills Sync

Use these scripts to keep the same `D:\Codex\skills` folder on two Windows computers.

Recommended remote storage: a private GitHub repository.

## One-Time Setup

On computer A:

```powershell
cd D:\Codex\skills
powershell -ExecutionPolicy Bypass -File .\_sync\setup-remote.ps1 "https://github.com/YOUR-ACCOUNT/YOUR-PRIVATE-REPO.git"
powershell -ExecutionPolicy Bypass -File .\_sync\push-skills.ps1
```

On computer B:

```powershell
mkdir D:\Codex
git clone "https://github.com/YOUR-ACCOUNT/YOUR-PRIVATE-REPO.git" D:\Codex\skills
```

Then restart Codex.

## Daily Use

Before editing skills:

```powershell
cd D:\Codex\skills
powershell -ExecutionPolicy Bypass -File .\_sync\pull-skills.ps1
```

After editing skills:

```powershell
cd D:\Codex\skills
powershell -ExecutionPolicy Bypass -File .\_sync\push-skills.ps1
```

Avoid editing the same Skill on both computers at the same time.
