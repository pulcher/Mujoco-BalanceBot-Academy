# Windows Setup

## Prerequisites

- Windows 10/11 (64-bit)
- Python 3.11 or newer — <https://www.python.org/downloads/>
  (check "Add python.exe to PATH" during install)
- Git — <https://git-scm.com/download/win>

## Steps

```powershell
git clone <repo-url> Mujoco-BalanceBot-Academy
cd Mujoco-BalanceBot-Academy

python -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pytest
```

If PowerShell blocks the activation script, run once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Verify

```powershell
python scripts/academy_doctor.py
```

See [installation verification](installation_verification.md) for
details and [platform troubleshooting](platform_troubleshooting.md)
if the viewer doesn't open.
