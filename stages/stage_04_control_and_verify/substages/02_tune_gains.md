# Sub-stage 4.2: Tune the Gains

Systematically explore `kp`, `ki`, `kd` until the bot balances.
This is the experimental heart of the stage.

Estimated time: 90 minutes.

## What you will create

A tuning workflow: a parameterized run script plus a results table
in NOTES.md comparing gain sets.

## Tuning strategy

Tune in this order — each term builds on the last:

1. **`kp` first, `ki = kd = 0`.** Increase until the bot responds
   but oscillates or chatters. If it doesn't respond at all, check
   the sign (4.1) and `gear`/`ctrlrange` (2.3).
2. **Add `kd`.** Derivative opposes motion — it dampens the
   oscillation `kp` introduced. Increase until oscillation shrinks
   without making the response sluggish.
3. **Add small `ki` last.** Integral removes steady-state error
   (e.g. constant lean). Keep it small — it is the term that causes
   windup and slow divergence when wrong.

## Parameterize the run

Make gains command-line arguments so you don't edit code per trial:

```python
import sys
kp, ki, kd = (float(x) for x in sys.argv[1:4]) if len(sys.argv) >= 4 \
    else (5.0, 0.0, 1.0)
```

Or use a dict sweep in one process:

```python
CANDIDATES = [
    (5, 0, 0), (10, 0, 0), (10, 0, 2), (10, 0.5, 2), (15, 0.2, 4),
]
for kp, ki, kd in CANDIDATES:
    result = run_trial(kp, ki, kd)   # returns survival time, max tilt
    print(kp, ki, kd, "->", result)
```

## Record every trial

| kp | ki | kd | survival (s) | max tilt (deg) | notes |
|----|----|----|--------------|----------------|-------|
| 5 | 0 | 0 | 0.8 | 90 | fell forward |
| ... | | | | | |

This table is evidence of systematic tuning for the final report.

## Run from a file (optional)

Prefer a file over writing the trial loop? The same parameterized
runner is in
[`examples/02_tune_gains.py`](../examples/02_tune_gains.py). From the
repo root:

```powershell
python stages/stage_04_control_and_verify/examples/02_tune_gains.py 10 0 2       # one trial
python stages/stage_04_control_and_verify/examples/02_tune_gains.py --sweep       # all candidates
```

## What good looks like

- Bot stays upright for many seconds, maybe wobbling.
- Small pushes (set `d.qpos` tilt or apply a brief `ctrl` pulse)
  produce a recovering oscillation, not a fall.
- Command stays within `ctrlrange` — if it's pinned at ±10 constantly,
  gains are too hot.

## Failure modes to recognize

- **Instant fall, wheels spinning wrong way** → sign error (4.1).
- **Rapid chatter/vibration** → `kd` too high or `dt` wrong; also
  check contact `solref` stiffness from 2.2.
- **Slow drift to one side** → need `ki`, or asymmetric geometry.
- **Works in viewer, fails headless** → you changed `opt.timestep` or
  are stepping twice per loop iteration.

## Documentation references

- [PID tuning (controlguru)](https://controlguru.com/pid-control-and-derivative-on-measurement/)
- [python-control tutorial](https://python-control.readthedocs.io/en/latest/examples/python-control_tutorial.html)
  — for analyzing closed-loop response formally.

## Verify

- [ ] At least 5 gain combinations tested and recorded.
- [ ] A gain set exists where the bot survives > 5 s upright.
- [ ] Final gains and the tuning path are in NOTES.md.
