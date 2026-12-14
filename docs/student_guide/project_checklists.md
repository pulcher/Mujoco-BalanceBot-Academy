# Project Checklists

Copy the relevant checklist into your journal or NOTES.md and check
items off as you complete them.

## Stage 1 — Foundations

- [ ] Environment verified (`academy_doctor.py` all green)
- [ ] Ran a sample simulation in the viewer
- [ ] Built/inspected falling box, rolling ball, pendulum
  (optionally double pendulum)
- [ ] Modified a model parameter and re-ran it
- [ ] Can explain body, joint, and geom roles

## Stage 2 — BalanceBot model

- [ ] Chassis and wheel geometry defined (dimensions in NOTES.md)
- [ ] Wheel hinge joints added with sensible damping
- [ ] Contact friction tuned on wheel geoms
- [ ] Two wheel motors in `actuators.xml` (`nu == 2`)
- [ ] Sensors defined in `sensors.xml` (tilt, gyro, wheel vel)
- [ ] Model loads, steps 100+ times, opens in viewer
- [ ] `test_mujoco_models.py` passes for `balance_bot.xml`

## Stage 3 — Simulate and observe

- [ ] `run_balance_bot.py` runs headless and in viewer
- [ ] Baseline run logged to `logs/` (.npy or CSV)
- [ ] Logged columns labeled (time, tilt, wheel vel, cmd)
- [ ] Labeled plots produced and explained
- [ ] Time-to-fall baseline recorded

## Stage 4 — Control and verify

- [ ] PID connected to sim loop with correct `dt`
- [ ] Command sign convention verified and documented
- [ ] ≥5 gain combinations tested; results table kept
- [ ] Bot survives >5 s upright with tuned gains
- [ ] Two disturbance types tested against written criteria
- [ ] Final plots: baseline vs controlled, tilt+cmd, recovery
- [ ] Write-up answers tuning/disturbance/limitations prompts
