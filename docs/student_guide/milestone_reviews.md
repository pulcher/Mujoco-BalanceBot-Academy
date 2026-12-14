# Milestone Reviews

Use these checkpoints to review your work at the end of each stage —
self-review first, then compare against the stage's completion
criteria in its README.

## End of Stage 1

- Demo: run `falling_box.xml` and `pendulum.xml` in the viewer.
- Explain: what does `freejoint` give a body that `hinge` doesn't?
- Evidence: modified model runs; `academy_doctor.py` all green.

## End of Stage 2

- Demo: load `balance_bot.xml`, print `nbody/njnt/nv/nu/nsensor`.
- Explain: why are wheels children of the chassis? What does
  `friction="1.0 ..."` on a wheel geom do?
- Evidence: model steps 100+ times; open-loop `ctrl` spins wheels.

## End of Stage 3

- Demo: show `logs/baseline_run.png` and explain the fall.
- Explain: which `mjData`/`sensordata` fields produced each logged
  column?
- Evidence: repeatable logging script; labeled plots.

## End of Stage 4 (final)

- Demo: run the controlled sim — bot balances, then recover from a
  disturbance.
- Show: baseline vs controlled tilt plot; tuning table; recovery plot.
- Explain: role of each PID term; known limitations.
- Evidence: `pytest` green; write-up complete per
  [grading rubric](grading_rubric.md).
