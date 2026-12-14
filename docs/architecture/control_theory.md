# Control Theory Reference

The control concepts this course uses, and where they appear.

## What the BalanceBot needs

The robot is an **inverted-pendulum-on-a-cart** class system: the
chassis is the pendulum, the wheels are the cart. It is
**open-loop unstable** — upright is an equilibrium, but any
disturbance grows without feedback. That is why Stage 4 exists.

## PID control

The course controller is a PID on tilt error:

```
u = kp·e + ki·∫e·dt + kd·de/dt
```

- **P** — proportional to tilt: pushes wheels to get under the lean.
- **I** — removes steady-state error (constant lean, uneven mass).
- **D** — opposes angular motion: damping. Most important term for
  stability; too little → oscillation, too much → chatter.

`src/controllers/pid.py` implements the basic form. The stage 4
sub-stages cover tuning order (P → D → I) and windup.

## LQR (reference)

`src/controllers/lqr.py` computes a discrete-time Linear Quadratic
Regulator gain via `scipy.linalg.solve_discrete_are`. LQR is the
"optimal" linear state-feedback alternative to hand-tuned PID —
useful for `models/control_theory/cartpole.xml` experiments and for
comparison in the Stage 4 write-up. It requires a linearized model
(`A`, `B` matrices), which is why the course sticks with PID for the
main deliverable.

## Key concepts to recognize

- **Feedback vs feedforward** — the controller only reacts to
  measured tilt; it doesn't predict.
- **Stability margin** — how big a disturbance the loop survives.
  Your Stage 4.3 test measures this empirically.
- **Sampling** — the controller runs once per `mj_step` (500 Hz at
  the default timestep). Real motor controllers run slower; a known
  sim-to-real gap.

## References

- [PID control and derivative on measurement](https://controlguru.com/pid-control-and-derivative-on-measurement/)
- [python-control library](https://python-control.readthedocs.io/en/latest/)
- [Underactuated Robotics (Tedrake)](https://underactuated.mit.edu/)
  — the standard free textbook; chapters on inverted pendulum and
  LQR are directly relevant.
