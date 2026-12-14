# Installation Verification

Run these checks after installing dependencies to confirm your
environment is ready for the course.

## Automated checks

From the repository root with your virtual environment activated:

```powershell
python scripts/verify_environment.py
python scripts/verify_mujoco_smoke_test.py
python scripts/academy_doctor.py
```

- `verify_environment.py` — Python version and required packages.
- `verify_mujoco_smoke_test.py` — loads a model and steps it 100
  times headlessly; prints the falling box's final height.
- `academy_doctor.py` — everything above plus loading every MJCF
  model in the repo and checking course files exist.

All three should pass before starting Stage 1.

## Manual checks

```powershell
python -c "import mujoco; print(mujoco.__version__)"
```

Should print a version number (4.x recommended).

```powershell
python -c "import mujoco, mujoco.viewer; \
m = mujoco.MjModel.from_xml_path('models/foundations/falling_box.xml'); \
d = mujoco.MjData(m); mujoco.viewer.launch_passive(m, d)"
```

Should open a window showing a blue box falling onto a floor. Close
the window to exit. If no window appears, see
[platform troubleshooting](platform_troubleshooting.md).

## Test suite

```powershell
python -m pytest tests/ -q
```

Expected: all tests pass; BalanceBot environment tests skip until
the Stage 2 model is built.
