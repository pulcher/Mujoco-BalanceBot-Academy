# Sub-stage 4.1: Connect the PID Controller

Close the loop: read tilt each step, compute a wheel command with
the PID controller, and apply it. This produces the first (probably
poorly tuned) balancing attempt.

Estimated time: 90 minutes.

## What you will create

`src/simulations/run_balance_bot_controlled.py` — the Stage 3
logging loop with a controller inside it.

## The control law

For a balance bot, wheel speed commands typically come from a PID on
tilt:

```
command = PID(kp, ki, kd).update(tilt_error, dt)
```

Both wheels usually get related commands — try `u = [cmd, cmd]`
(drive straight) or a split for turning. Start with identical
commands.

## Walkthrough

### 1. The loop ordering that matters

```python
import mujoco
import numpy as np
from src.controllers.pid import PID
from src.simulations.balance_bot_env import BalanceBotEnv

env = BalanceBotEnv()
DT = env.model.opt.timestep

kp, ki, kd = 5.0, 0.0, 1.0   # starting guess - tune in 4.2
controller = PID(kp, ki, kd)

obs = env.reset()
for i in range(5000):
    tilt = obs[0]
    cmd = controller.update(tilt, DT)
    cmd = float(np.clip(cmd, -10.0, 10.0))  # respect ctrlrange
    obs, done, _ = env.step([cmd, cmd])
    if done:
        print(f"fell at step {i} ({i * DT:.2f} s)")
        break
```

Ordering rules:

1. **Observe** → compute error → **command** → `env.step()`.
   `mj_step` integrates one timestep; `ctrl` must be set *before* it.
2. `dt` must be `model.opt.timestep` (0.002 s default) — the PID's
   integral and derivative terms depend on it.
3. Clip commands to the actuator `ctrlrange` you set in Stage 2.3 —
   the model clamps anyway, but clipping keeps the logged signal
   honest.

### 2. Sign convention

If the bot falls *forward* (positive tilt) the wheels must drive
*forward* to get under the chassis — or backward, depending on your
geometry. If it diverges immediately, flip the sign of `kp` (or
negate the error: `controller.update(-tilt, DT)`). Determine the
correct sign empirically in the viewer and **record it in NOTES.md**.

### 3. Integral windup

`src/controllers/pid.py` is a plain PID — no anti-windup. With `ki`
large and a sustained tilt error, `self.i` grows unbounded and the
command saturates. For now keep `ki` small or zero; Stage 4.2 covers
why.

## Run from a file (optional)

Prefer a file over writing the loop? The same controller loop is in
[`examples/01_connect_controller.py`](../examples/01_connect_controller.py).
From the repo root:

```powershell
python stages/stage_04_control_and_verify/examples/01_connect_controller.py
python stages/stage_04_control_and_verify/examples/01_connect_controller.py --kp 10 --kd 2
```

## What it should look like

- First attempts will still fall — possibly faster if the sign is
  wrong. A correct-sign P-only controller (`ki=kd=0`) should at least
  delay the fall or produce visible corrective wheel motion.
- Plot tilt from this run vs the Stage 3 baseline — even a small
  improvement proves the loop is connected.

## Try it

- Log `cmd` alongside tilt (reuse the 3.2 logging pattern) and plot
  both — you should see the command react to tilt even if balance
  fails.
- Try commanding only one wheel (`[cmd, 0]`) — the bot will pivot;
  instructive for understanding actuation geometry.

## Documentation references

- [PID control and derivative on measurement](https://controlguru.com/pid-control-and-derivative-on-measurement/)
- [Simulation programming — control](https://mujoco.readthedocs.io/en/stable/programming/simulation.html)
- `src/controllers/pid.py` — read it; note `update(e, dt)` semantics.

## Verify

- [ ] Controller output visibly affects wheel motion.
- [ ] `dt` used by the PID equals `model.opt.timestep`.
- [ ] Command sign convention is documented in NOTES.md.
- [ ] Tilt + command are logged for comparison plots.
