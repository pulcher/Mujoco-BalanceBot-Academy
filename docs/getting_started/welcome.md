# Welcome

This repository contains a four-week, simulation-only course for
building a two-wheeled BalanceBot in MuJoCo.

## What you will build

A simulated robot that balances upright on two wheels, recovers from
a small disturbance, and produces plots of its tilt and control
output. No physical hardware is required — everything runs in the
MuJoCo physics simulator on your computer.

## How the course works

- Work through the stages in order under `stages/`. Each stage has a
  README with activities, time estimates, and completion criteria,
  plus sub-stage walkthroughs with example code.
- Keep a journal (see `docs/student_guide/journal_template.md`) and
  check off `CHECKLIST.md` items as you go.
- Use `scripts/academy_doctor.py` any time to verify your environment
  and that every model loads.

## Suggested first step

Follow the setup guide for your platform
([Windows](setup_windows.md), [Linux](setup_linux.md),
[macOS](setup_macos.md)), then run:

```bash
python scripts/verify_environment.py
python scripts/academy_doctor.py
```

Both should report all checks passing before you start Stage 1.
