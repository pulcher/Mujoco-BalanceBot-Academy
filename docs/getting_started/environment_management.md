# Environment Management

## Virtual environment

Always work inside the project virtual environment:

```bash
# Linux/macOS, or Windows Git Bash
source .venv/bin/activate
```

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Windows Command Prompt
.venv\Scripts\activate.bat
```

Your prompt should show `(.venv)`. If `mujoco` or `pytest` commands
fail with "not recognized", the environment is not active.

## Installing and updating

```bash
pip install -r requirements.txt   # course dependencies
pip install pytest                # test runner (not in requirements)
```

After pulling repo changes that touch `requirements.txt`, re-run the
install command.

## Health check

```bash
python scripts/academy_doctor.py
```

This is the single command to run when something seems off — it
checks the Python version, all packages, every MJCF model, and the
course scripts/tests.

## Common situations

| Symptom | Fix |
|---|---|
| `ModuleNotFoundError: mujoco` | Activate `.venv`, or reinstall: `pip install -r requirements.txt` |
| `pytest: command not found` | `pip install pytest` inside the venv |
| Viewer window doesn't appear | See [platform troubleshooting](platform_troubleshooting.md) |
| Tests can't import `src.*` | Run `python -m pytest` from the repo root (not `pytest` from another directory) |
