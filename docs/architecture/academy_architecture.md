# Academy Architecture

How this repository is organized and how the pieces fit together.

## Repository layout

```
models/            MJCF model files
  foundations/     Stage 1 teaching models (falling box, ball, pendulums)
  balance_bot/     Stage 2 student-built model (balance_bot.xml +
                   actuators.xml + sensors.xml via <include>)
  control_theory/  Reference models (cartpole)
src/
  simulations/     run_*.py scripts and balance_bot_env.py
  controllers/     pid.py, lqr.py
  visualization/   plotting examples
scripts/           verify_*.py and academy_doctor.py utilities
stages/            stage_0N_*/README.md + CHECKLIST.md + NOTES.md
                   + substages/NN_*.md guided walkthroughs
tests/             pytest suite (models, PID, LQR, env)
docs/              curriculum, getting started, student guide,
                   architecture notes
```

## Data flow

```
MJCF files ──► mujoco.MjModel/MjData ──► mj_step loop
                     │                        │
                     ▼                        ▼
              sensors/ctrl           controllers (PID/LQR)
                     │                        │
                     └──────► logs/plots ◄────┘
```

- **Model layer** (`models/`): pure MJCF — bodies, joints, geoms,
  actuators, sensors. No Python.
- **Simulation layer** (`src/simulations/`): loads MJCF, steps
  `mj_step`, exposes `BalanceBotEnv` (reset/step/observation).
- **Control layer** (`src/controllers/`): PID and LQR compute
  `data.ctrl` commands from observations.
- **Analysis layer** (`src/visualization/`, `logs/`): recorded
  trajectories → labeled plots for assessment.

## Design principles

- **Models are the deliverable.** Stage 2's XML files start empty on
  purpose — the sub-stages walk through building them.
- **Includes keep concerns separate.** `actuators.xml` and
  `sensors.xml` let students swap actuator/sensor strategies without
  touching kinematics.
- **Headless-first.** Every activity works without the viewer so the
  course runs on servers, WSL, and CI.
- **Tests guard the models.** `test_mujoco_models.py` loads every XML
  so broken MJCF fails fast.
