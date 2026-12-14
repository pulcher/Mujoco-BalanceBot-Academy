# Reinforcement Learning (Out of Scope)

RL is intentionally not part of this four-week course. This note
records why, and what it would take to add later.

## Why it's excluded

- The course goal is a **PID-controlled** balance behavior — a
  classical-control deliverable that is understandable, tunable, and
  gradable in 16 hours.
- RL needs many thousands of simulated episodes to train; even at
  MuJoCo speeds that's a different time budget and a different skill
  set (reward design, policy gradients, sim resets).
- The course overview explicitly defers it; `ROADMAP.md` lists it
  under future work.

## What RL would add

An RL approach would replace the hand-tuned PID with a learned
policy: observations (tilt, rates, wheel velocities) → actions (wheel
torques). MuJoCo is the standard training simulator for this —
see `mujoco.mjx` for GPU-accelerated training if you explore it.

## If you want to experiment anyway

- The `BalanceBotEnv` wrapper is deliberately gym-flavored
  (`reset`/`step`/`observation`) so an RL loop could wrap it.
- Keep it in a branch — the graded deliverable stays PID.

## References

- [MuJoCo XLA (MJX)](https://mujoco.readthedocs.io/en/stable/mjx.html)
- [Gymnasium](https://gymnasium.farama.org/) — the API `BalanceBotEnv`
  loosely follows.
- [Spinning Up (OpenAI)](https://spinningup.openai.com/) — RL primer.
