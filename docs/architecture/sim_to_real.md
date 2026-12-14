# Sim-to-Real (Separate Academy)

Physical deployment is explicitly **out of scope** for this
repository — see `stages/stage_05_sim_to_real/README.md` and
`ROADMAP.md`. This note summarizes what the separate academy will
need to cover, so sim work here lays the right groundwork.

## The reality gap

A sim that balances says nothing about hardware until you close the
gap between model and machine:

- **Actuators** — real motors have torque limits, backlash, delay,
  and dead zones; the sim's `motor`/`gear` is ideal.
- **Sensors** — real IMUs drift and are noisy; sim `gyro`/`framequat`
  are exact.
- **Contact** — floor friction varies; wheel slip is hard to model.
- **Timing** — sim steps at a fixed 500 Hz; real control loops jitter.

## What the future academy covers

- Domain randomization (varying mass, friction, gains in sim).
- System identification (measuring real parameters, updating MJCF).
- State estimation (fusing IMU + wheel encoders, like a real robot).
- Hardware: frame, motors, drivers, microcontroller, safety.

## What to preserve now

- Keep modeling assumptions in NOTES.md — they become the first
  fidelity checklist.
- Log raw signals (not just plots) in a format that maps to real
  sensor logs.
- Prefer parameterized gains/geometry over hardcoded values —
  you'll retune everything on hardware anyway.
