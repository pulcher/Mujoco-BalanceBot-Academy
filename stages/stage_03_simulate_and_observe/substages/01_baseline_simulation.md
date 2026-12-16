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

`src/simulations/run_pendulum.py` shows the pattern:

```python
import mujoco, mujoco.viewer
model = mujoco.MjModel.from_xml_path("models/pendulum.xml")
data = mujoco.MjData(model)
with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        mujoco.mj_step(model, data)
        viewer.sync()
```

Adapt it for the BalanceBot:

```python
import mujoco, mujoco.viewer

model = mujoco.MjModel.from_xml_path("models/balance_bot/balance_bot.xml")
data = mujoco.MjData(model)

with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        mujoco.mj_step(model, data)
        viewer.sync()
```

Run it. The bot will fall over within a second or two — with no
controller and `ctrl = 0`, gravity wins immediately. **That is the
correct baseline**: this run documents open-loop behavior.

### 2. Headless variant

For logging and tests you don't want a viewer window. Step a fixed
number of iterations instead:

```python
STEPS = 1000  # 10 s at the default 2 ms timestep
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
obs = env.reset()
for _ in range(500):
    obs, done, _ = env.step([0.0, 0.0])
    if done:
        break
print("final tilt (rad):", obs[0])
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

- Viewer run: bot stands briefly, tips, and crashes — record roughly
  how long it stayed up.
- Headless run: completes 1000 steps; `obs[0]` (tilt) grows past
  ~1 rad before `done` triggers.

## Try it

- Change `STEPS` and time how long the bot survives — this number is
  your "before control" baseline for the Stage 4 report.
- Apply a constant wheel command (`env.step([2.0, 2.0])`) and watch
  the bot drive then fall — open-loop actuation without balance.

## Documentation references

- [Python: loading and stepping](https://mujoco.readthedocs.io/en/stable/python.html)
- [Simulation programming](https://mujoco.readthedocs.io/en/stable/programming/simulation.html)
- [Viewer](https://mujoco.readthedocs.io/en/stable/programming/visualization.html)

## Verify

- [ ] `run_balance_bot.py` runs in the viewer and headless.
- [ ] You can state the timestep and total simulated duration.
- [ ] Baseline fall-over behavior is noted in NOTES.md.
