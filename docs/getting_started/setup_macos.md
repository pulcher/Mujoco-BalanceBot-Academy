# macOS Setup

## Prerequisites

- macOS 12+ (Apple Silicon or Intel)
- Python 3.11+ — `brew install python` or the python.org installer
- Git (included with Xcode Command Line Tools: `xcode-select --install`)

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

## Verify

```bash
python scripts/academy_doctor.py
python scripts/verify_mujoco_viewer.py
```

The MuJoCo viewer uses Metal on Apple Silicon and OpenGL on Intel —
both work out of the box on a normal desktop session.
