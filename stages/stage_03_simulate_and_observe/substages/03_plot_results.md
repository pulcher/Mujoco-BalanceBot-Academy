# Sub-stage 3.3: Plot and Analyze Results

Turn the logged array into labeled plots that show what the
uncontrolled robot does — this is the "before" picture Stage 4 will
compare against.

Estimated time: 75 minutes.

## What you will create

`src/visualization/plot_balance_bot.py` — reads a log file and
produces labeled PNGs (and an optional interactive window).

## Walkthrough

### 1. Minimal plot

`src/visualization/plot_example.py` is the skeleton. For real data:

```python
import matplotlib.pyplot as plt
import numpy as np

log = np.load("logs/balance_bot_baseline.npy")
t, tilt = log[:, 0], log[:, 1]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t, np.rad2deg(tilt), label="chassis tilt")
ax.axhline(0, color="gray", linewidth=0.5)
ax.set_xlabel("time (s)")
ax.set_ylabel("tilt (deg)")
ax.set_title("BalanceBot — open loop")
ax.legend()
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig("logs/tilt_baseline.png", dpi=150)
plt.show()
```

### 2. Multi-panel figure

The stage deliverable wants tilt **and** control/state signals
together:

```python
fig, axes = plt.subplots(3, 1, figsize=(8, 8), sharex=True)
axes[0].plot(t, np.rad2deg(log[:, 1])); axes[0].set_ylabel("tilt (deg)")
axes[1].plot(t, log[:, 2], label="left"); axes[1].plot(t, log[:, 3],
         label="right"); axes[1].set_ylabel("wheel vel (rad/s)")
axes[1].legend()
axes[2].plot(t, log[:, 4]); axes[2].set_ylabel("cmd")
axes[2].set_xlabel("time (s)")
for ax in axes:
    ax.grid(True, alpha=0.3)
fig.suptitle("BalanceBot baseline run")
fig.tight_layout()
fig.savefig("logs/baseline_run.png", dpi=150)
```

### 3. Analysis questions to answer in NOTES.md

- At what time does tilt exceed, say, 10°? (time-to-fall)
- Do the wheels spin before the fall? (they shouldn't — `cmd = 0`)
- Is the fall smooth or does it oscillate first? (smooth = expected;
  oscillation might mean contact jitter — check `friction`/`solref`)

## Run from a file (optional)

Prefer a file over writing the plotting code? The same multi-panel
example is in
[`examples/03_plot_results.py`](../examples/03_plot_results.py). From
the repo root (run 3.2's example first if the log is missing):

```powershell
python stages/stage_03_simulate_and_observe/examples/03_plot_results.py
```

## What it should look like

- `logs/baseline_run.png`: three stacked panels, shared time axis,
  labeled — tilt climbs to ~90° within a second or two.
- The figure is self-explanatory: a reviewer can read it without you.

## Try it

- Overlay two runs (different `gear` or friction) on one axes with a
  legend — this is the same technique Stage 4 uses for gain tuning.
- Plot tilt in radians vs degrees; pick one and be consistent.

## Documentation references

- [Matplotlib pyplot tutorial](https://matplotlib.org/stable/tutorials/pyplot.html)
- [Matplotlib subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html)

## Verify

- [ ] Plots are labeled (axes, units, title) and saved to `logs/`.
- [ ] You can verbally explain what the baseline plot shows.
- [ ] The time-to-fall number is recorded for the Stage 4 comparison.
