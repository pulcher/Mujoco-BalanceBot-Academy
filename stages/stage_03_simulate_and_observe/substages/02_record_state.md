# Sub-stage 3.2: Record State and Sensor Data

Extend the baseline script to log the signals a balance controller
will need — tilt, wheel velocities, and motor commands — at every
simulation step.

Estimated time: 60 minutes.

## What you will create

A logging loop inside `run_balance_bot.py` (or a new
`src/simulations/record_balance_bot.py`) that stores per-step
measurements in arrays.

## What to record

| Signal | Source | Why |
|---|---|---|
| time | `step * model.opt.timestep` | x-axis for plots |
| tilt (rad) | `env.tilt` or chassis quaternion | the primary output |
| tilt rate | `env.observation` gyro / finite difference | damping term later |
| wheel velocities | `data.qvel[jnt_dofadr[...]]` | actuator feedback |
| control output | `data.ctrl` | what the controller commanded |

## Walkthrough

```python
import mujoco
import numpy as np
from src.simulations.balance_bot_env import BalanceBotEnv

env = BalanceBotEnv()
obs = env.reset()

STEPS = 2000
log = np.zeros((STEPS, 5))  # t, tilt, wheel_vel_l, wheel_vel_r, cmd

for i in range(STEPS):
    cmd = np.array([0.0, 0.0])          # open loop for now
    obs, done, _ = env.step(cmd)
    t = i * env.model.opt.timestep
    log[i] = [t, obs[0], obs[1], obs[2], cmd[0]]
    if done:
        log = log[:i + 1]
        break

np.save("logs/balance_bot_baseline.npy", log)
print(f"logged {len(log)} steps, final tilt = {log[-1, 1]:.2f} rad")
```

Key points:

- Preallocate `log` with `np.zeros` — appending to a Python list of
  arrays is slower and fiddlier.
- `env.step()` returns `obs = [tilt, left_wheel_vel, right_wheel_vel]`
  — see `balance_bot_env.py`. If you didn't use the env, read
  `data.sensordata` directly using `model.sensor_adr`/`sensor_dim`
  offsets (sub-stage 2.4 shows how).
- Save under `logs/` (already gitignored) or `results/` — not in
  `models/` or `src/`.

### Alternative: CSV for inspection

```python
import csv
with open("logs/baseline.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["t", "tilt", "wheel_vel_l", "wheel_vel_r", "cmd"])
    w.writerows(log)
```

CSV opens in Excel/VS Code for quick eyeballing; `.npy` is better
for plotting in Stage 3.3.

## Run from a file (optional)

Prefer a file over writing the loop yourself? The same logging
example is in
[`examples/02_record_state.py`](../examples/02_record_state.py). From
the repo root:

```powershell
python stages/stage_03_simulate_and_observe/examples/02_record_state.py
```

It writes `logs/balance_bot_baseline.npy` — the file 3.3 plots.

## What it should look like

- `logs/balance_bot_baseline.npy` exists; shape `(N, 5)` with N ≤
  STEPS (fewer if the bot fell and `done` triggered).
- Tilt column grows smoothly from ~0 to >1 rad — no NaNs.

## Try it

- Log `data.sensordata` wholesale and map columns via
  `model.sensor_adr` — good practice for Stage 4.
- Time a 10 000-step run; if it's slow, check whether you're calling
  `mj_forward` redundantly (the env doesn't — `mj_step` already
  forwards).

## Documentation references

- [Python: mjData fields](https://mujoco.readthedocs.io/en/stable/python.html)
- [Python: numpy basics](https://numpy.org/doc/stable/user/quickstart.html)

## Verify

- [ ] A run produces a log file with finite values.
- [ ] Columns are labeled (array docstring, CSV header, or NOTES.md).
- [ ] You can explain which `mjData`/`sensordata` fields each column
  came from.
