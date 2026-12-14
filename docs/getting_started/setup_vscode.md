# VS Code Setup

Recommended configuration for working through the course in VS Code.

## Python extension

Install the **Python** extension (Microsoft). Open the repository
folder and select the interpreter:

1. `Ctrl+Shift+P` → "Python: Select Interpreter"
2. Choose `.venv/Scripts/python.exe` (Windows) or
   `.venv/bin/python` (Linux/macOS)

## Launch configurations

Create `.vscode/launch.json` for one-click simulation runs:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Pendulum viewer",
      "type": "debugpy",
      "request": "launch",
      "program": "src/simulations/run_pendulum.py",
      "cwd": "${workspaceFolder}",
      "console": "integratedTerminal"
    },
    {
      "name": "Verify environment",
      "type": "debugpy",
      "request": "launch",
      "program": "scripts/verify_environment.py",
      "cwd": "${workspaceFolder}",
      "console": "integratedTerminal"
    }
  ]
}
```

Add entries for `run_balance_bot.py` once you create it in Stage 3.

## Testing

The **Python** extension discovers `tests/` automatically. Open the
Testing panel and run all tests, or use:

```powershell
python -m pytest tests/ -q
```

## MJCF editing

VS Code has no dedicated MJCF extension, but XML highlighting works
autonomatically. The
[MJCF XML reference](https://mujoco.readthedocs.io/en/stable/XMLreference.html)
is the authoritative schema — keep it open while editing models.
