# Sub-stage 4.3: Disturbance and Recovery Test

Prove the tuned controller does more than balance a perfect initial
condition — knock the bot and show it recovers.

Estimated time: 60 minutes.

## What you will create

A repeatable disturbance test in the controlled sim script, plus
pass/fail criteria.

## Disturbance options (pick at least two)

1. **Initial tilt** — `env.reset(tilt=0.15)` (~8.6°). Simplest.
2. **Mid-run impulse** — apply a wheel torque pulse for N steps:

   ```python
   if 2.0 < t < 2.2:
       action = [cmd + 8.0, cmd - 8.0]  # twist disturbance
   ```

3. **Push via qpos** — directly rotate the chassis quaternion mid-run
   (equivalent to being bumped).

## Defining "recovered"

Set numeric criteria *before* running — the course overview leaves
the exact threshold to you once the model is fixed. Example:

- |tilt| < 5° within 3 s of the disturbance, and
- stays < 10° for the remaining run, and
- doesn't hit the `done` fall threshold.

Write your chosen thresholds in NOTES.md — they go in the report.

## Walkthrough

```python
def run_trial(kp, ki, kd, disturbance="tilt", seed=0):
    env = BalanceBotEnv()
    ctrl = PID(kp, ki, kd)
    obs = env.reset(tilt=0.15 if disturbance == "tilt" else 0.0)
    t = 0.0
    recovered_at = None
    for i in range(5000):
        cmd = float(np.clip(ctrl.update(obs[0], env.model.opt.timestep),
                            -10, 10))
        obs, done, _ = env.step([cmd, cmd])
        t = i * env.model.opt.timestep
        if recovered_at is None and abs(obs[0]) < np.deg2rad(5):
            recovered_at = t
        if done:
            return {"fell": True, "recovered_at": recovered_at}
    return {"fell": False, "recovered_at": recovered_at}
```

Run it for your tuned gains and at least one neighboring gain set —
showing the tuned gains recover *better* is stronger evidence than a
single pass.

## Run from a file (optional)

Prefer a file over writing `run_trial`? The same disturbance test is
in
[`examples/03_disturbance_test.py`](../examples/03_disturbance_test.py).
From the repo root:

```powershell
python stages/stage_04_control_and_verify/examples/03_disturbance_test.py 10 0.5 2
```

Pass your tuned `kp ki kd` as arguments; it reports whether the bot
recovered from the initial tilt.

## What it should look like

- Tilt plot shows a bump/disturbance signature then decay back to
  ~0 — the classic recovery curve.
- Command plot shows a saturated corrective spike then settling.

## Try it

- Increase disturbance magnitude (0.15 → 0.3 rad) until recovery
  fails — that boundary is useful report material ("robust to ~X°").
- Test with `ki = 0` vs your tuned `ki` — does the integrator help
  steady-state lean after recovery?

## Documentation references

- Stage 3.2 logging pattern for capturing the recovery curve.
- [PID derivative-on-measurement](https://controlguru.com/pid-control-and-derivative-on-measurement/)
  — relevant if you later switch the derivative term to act on
  gyro rate instead of differentiating tilt.

## Verify

- [ ] At least two disturbance types tested.
- [ ] Pass/fail thresholds were written down *before* testing.
- [ ] Recovery (or failure boundary) is demonstrated with plots.
