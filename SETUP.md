# Setup Guide

Works on Windows, Linux, and macOS. Pick your platform guide:

- [Windows](docs/getting_started/setup_windows.md)
- [Linux](docs/getting_started/setup_linux.md)
- [macOS](docs/getting_started/setup_macos.md)
- [VS Code](docs/getting_started/setup_vscode.md) (any OS)

## Prerequisites (all platforms)

- Python 3.11 or newer
- Git

## Create a virtual environment

```bash
python -m venv .venv
```

## Activate it

```powershell
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
```

```bash
# Windows (Command Prompt)
.venv\Scripts\activate.bat

# Linux / macOS
source .venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
pip install pytest
```

## Verify

```bash
python scripts/academy_doctor.py
```

All checks should pass. See
[installation verification](docs/getting_started/installation_verification.md)
for details and
[troubleshooting](docs/getting_started/troubleshooting.md) if anything
fails.
