# Sub-stage 4.4: Capture Plots and Write Up Results

Package the evidence: labeled plots, the tuning table, and a short
explanation of what the controller does and where it struggles.

Estimated time: 60 minutes.

## What you will create

- `logs/` figures: baseline vs controlled tilt, control output, and
  the disturbance recovery run.
- A results write-up (NOTES.md section or a `results.md` in this
  stage folder) answering the prompts below.

## Required plots

1. **Baseline vs controlled tilt** — Stage 3 baseline and the tuned
   run on shared axes. The contrast is the headline result.
2. **Tilt + control output** — controlled run, stacked panels
   (tilt deg, wheel velocities, command).
3. **Recovery run** — the disturbance test from 4.3 with the
   recovery threshold marked (`axhline`/`axvspan`).

Reuse `src/visualization/plot_balance_bot.py` from Stage 3.3 —
extend it to overlay runs rather than duplicating plotting code.

## Write-up prompts

Answer each in a few sentences:

- What are your final `kp`, `ki`, `kd` values, and how were they
  found?
- What does each term contribute (which oscillation did `kd` fix,
  what steady-state error did `ki` remove)?
- How large a disturbance can the bot recover from?
- Where does the controller struggle — large tilts, sustained
  pushes, asymmetric loads?
- What modeling simplifications (freejoint chassis, no motor
  dynamics) limit how well this transfers to real hardware?

## Grading alignment

Check `docs/student_guide/grading_rubric.md` and
`docs/curriculum/course_overview.md` — the final assessment wants:
balanced upright ✓, recovery from small disturbance ✓, labeled
plots of tilt and control output ✓, short explanation of tuning ✓.

## Verify

- [ ] All three plots exist, are labeled, and are referenced in the
  write-up.
- [ ] Write-up answers all five prompts.
- [ ] Numeric thresholds (recovery angle, survival time) are stated.
- [ ] `python -m pytest tests/ -q` still passes.
