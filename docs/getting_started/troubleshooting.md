# Troubleshooting

Common problems and fixes, roughly in order of how early they hit.

## Setup problems

| Problem | Fix |
|---|---|
| `python` not found | Install Python 3.11+ and tick "Add to PATH"; restart terminal |
| `pip install` fails on `mujoco` | Upgrade pip: `python -m pip install --upgrade pip`, then retry |
| `Activate.ps1` blocked (Windows) | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| Import errors everywhere | You are probably not in the venv — see [environment management](environment_management.md) |

## Model problems

| Problem | Fix |
|---|---|
| `XML parse error` | Check tag balance; MJCF is strict XML — every open tag needs a close |
| `mass and inertia ... must be larger than mjMINVAL` | A body with joints needs at least one geom with mass |
| `Undefined name` for joint/sensor/actuator | Names in `joint="..."`/`objname="..."` must match `name=` attributes exactly |
| Model loads but nothing moves | Missing `<freejoint/>` or joint on the body — fixed bodies can't move |
| Contact explodes / NaN | Geoms intersecting at start, or `solref`/`timestep` mismatch — see [platform troubleshooting](platform_troubleshooting.md) |

## Simulation problems

| Problem | Fix |
|---|---|
| Bot falls instantly with controller on | Check PID sign convention — see sub-stage 4.1 |
| `data.ctrl` has wrong length | Actuator count ≠ what you're commanding — check `m.nu` |
| `sensordata` values look wrong | Each sensor has a width (`model.sensor_dim`) — framequat=4, gyro=3, jointpos/vel=1 |
| Plots are empty | Check the log array wasn't truncated to zero rows (`done` on step 0) |

## Test problems

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: src` | Run `python -m pytest` from the repo root |
| BalanceBot env tests skip | Expected until the Stage 2 model is complete — not a failure |
| `test_mujoco_models` fails on `balance_bot.xml` | Your in-progress model has an MJCF error — the test is doing its job |

## Getting help

- [MuJoCo documentation](https://mujoco.readthedocs.io/en/stable/)
- [MuJoCo XML reference](https://mujoco.readthedocs.io/en/stable/XMLreference.html)
- Run `python scripts/academy_doctor.py` and include its output.
