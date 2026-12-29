# Sub-stage 3.1: Baseline Simulation

Run the finished BalanceBot model in a repeatable script — first
headless, then in the viewer — and confirm you can step the
simulation programmatically.

Estimated time: 45 minutes.

## What you will create

`src/simulations/run_balance_bot.py` — a script that loads
`balance_bot.xml` and steps it for a fixed duration.

## Walkthrough

### 1. The basic loop

`src/simulations/run_pendulum.py` shows the pattern — `viewer.launch`
opens the full Simulate GUI, which steps the model itself:

```python
import mujoco, mujoco.viewer
model = mujoco.MjModel.from_xml_path("models/foundations/pendulum.xml")
data = mujoco.MjData(model)
mujoco.viewer.launch(model, data)
```

Adapt it for the BalanceBot:

```python
import math
import mujoco, mujoco.viewer

model = mujoco.MjModel.from_xml_path("models/balance_bot/balance_bot.xml")
data = mujoco.MjData(model)

# Free-joint quaternion [w, x, y, z]: start 0.1 rad pitched about Y.
data.qpos[3:7] = [math.cos(0.05), 0.0, math.sin(0.05), 0.0]
mujoco.mj_forward(model, data)
mujoco.viewer.launch(model, data)
```

This model starts perfectly upright and symmetric, so a zero-control
run can remain upright due to the idealized setup. To make the fall
repeatable, give it a small initial pitch (0.1 rad) before launching.
The ready-made `--viewer` example does this. With no controller and
`ctrl = 0`, the bot then tips and settles against the floor — the
baseline documents open-loop behavior.

### 2. Headless variant

For logging and tests you don't want a viewer window. Step a fixed
number of iterations instead:

```python
STEPS = 1000  # 2 s at the default 2 ms timestep
data = mujoco.MjData(model)
for _ in range(STEPS):
    mujoco.mj_step(model, data)
```

Check `model.opt.timestep` — MuJoCo's default is 0.002 s, so 1000
steps = 2 seconds of simulated time.

### 3. Or use the env wrapper

`src/simulations/balance_bot_env.py` already wraps load/reset/step:

```python
from src.simulations.balance_bot_env import BalanceBotEnv

env = BalanceBotEnv()
obs = env.reset(tilt=0.1)
for _ in range(1000):
    obs, done, _ = env.step([0.0, 0.0])
    if done:
        break
print("done:", done, "final tilt (rad):", obs[0])
```

Run from the repo root so `src` imports resolve.

## Run from a file (optional)

Prefer a file over writing `run_balance_bot.py` from scratch? A
ready-made version covering all three variants is in
[`examples/01_baseline_simulation.py`](../examples/01_baseline_simulation.py).
From the repo root:

```powershell
python stages/stage_03_simulate_and_observe/examples/01_baseline_simulation.py          # headless
python stages/stage_03_simulate_and_observe/examples/01_baseline_simulation.py --viewer  # interactive
python stages/stage_03_simulate_and_observe/examples/01_baseline_simulation.py --env     # env wrapper
```

## What it should look like

- Viewer run (`--viewer`): starts with a small pitch and tips over.
- Headless run: completes 1000 steps, which is 2 s at the default
  timestep. This basic run only checks stepping; it does not calculate
  `obs` or `done`.
- Env run (`--env`): starts at 0.1 rad pitch; `obs[0]` grows past the
  30-degree (`~0.52` rad) fall threshold and `done` becomes `True`.

## Try it

- Change the initial tilt or `STEPS` and record the fall time — this is
  your "before control" baseline for the Stage 4 report.
- Apply a constant wheel command (`env.step([0.01, 0.01])`) and watch
  the bot drive then fall — open-loop actuation without balance.

## Documentation references

- [Python: loading and stepping](https://mujoco.readthedocs.io/en/stable/python.html)
- [Simulation programming](https://mujoco.readthedocs.io/en/stable/programming/simulation.html)
- [Viewer](https://mujoco.readthedocs.io/en/stable/programming/visualization.html)

## Verify

- [ ] `run_balance_bot.py` runs in the viewer and headless.
- [ ] You can state the timestep and total simulated duration.
- [ ] Baseline fall-over behavior is noted in NOTES.md.
