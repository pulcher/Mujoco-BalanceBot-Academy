# Grading Rubric

Suggested weighting for the four-week simulation course. Adjust to
your course's policy — the stage completion criteria in each stage
README are the authoritative checklist.

| Component | Weight | What earns full marks |
|---|---|---|
| Stage 1 — Foundations | 10% | Models run; learner can explain body/joint/geom; modified model works |
| Stage 2 — BalanceBot model | 25% | MJCF loads and runs; chassis/wheels/joints/contact/geoms correct; sensors and actuators exposed; assumptions documented |
| Stage 3 — Simulate and observe | 20% | Repeatable logging; labeled plots of tilt and state; behavior explained |
| Stage 4 — Control and verify | 35% | Working PID balance; recovery from small disturbance; labeled plots; tuning explained |
| Journal / process | 10% | Regular entries; decisions and failures recorded |

## Stage 4 evidence checklist

- [ ] Bot balances upright (survives >5 s from upright start)
- [ ] Recovers from a small initial tilt or disturbance
- [ ] Labeled plots: tilt and control output (minimum)
- [ ] Final gain values + how they were found
- [ ] Statement of recovery thresholds used
- [ ] Brief explanation of controller behavior and limitations

## Common deductions

- Plots without axis labels or units.
- Single lucky gain with no tuning evidence.
- "It works on my machine" — include `academy_doctor.py` output or
  notes on environment differences.
- Missing journal entries for stages with documented struggles.
