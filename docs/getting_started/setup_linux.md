# Linux Setup

## Prerequisites

- Python 3.11+ and `python3-venv`
- Git
- A working GL/Vulkan-capable display for the interactive viewer
  (most desktop environments qualify; for WSL2 see
  [platform troubleshooting](platform_troubleshooting.md))

## Steps

```bash
git clone <repo-url> Mujoco-BalanceBot-Academy
cd Mujoco-BalanceBot-Academy

python3 -m venv .venv
source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
pip install pytest
```

On Debian/Ubuntu, if `python3 -m venv` fails, install the missing
piece first:

```bash
sudo apt install python3-venv
```

## Verify

```bash
python scripts/academy_doctor.py
python scripts/verify_mujoco_viewer.py
```

The viewer check should open a window briefly; on headless servers it
reports `SKIP`, which is fine — all modeling work can be done
headless.
