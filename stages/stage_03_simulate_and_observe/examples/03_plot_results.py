"""Sub-stage 3.3 example: plot baseline results.

File-based version of the inline examples in
stages/stage_03_simulate_and_observe/substages/03_plot_results.md —
reads logs/balance_bot_baseline.npy and writes logs/baseline_run.png.
Run 02_record_state.py first if the log does not exist yet.

Run from anywhere::

    python stages/stage_03_simulate_and_observe/examples/03_plot_results.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import matplotlib.pyplot as plt
import numpy as np

LOG_PATH = ROOT / "logs" / "balance_bot_baseline.npy"
OUT_PATH = ROOT / "logs" / "baseline_run.png"


def main():
    log = np.load(LOG_PATH)
    t = log[:, 0]

    fig, axes = plt.subplots(3, 1, figsize=(8, 8), sharex=True)
    axes[0].plot(t, np.rad2deg(log[:, 1]))
    axes[0].set_ylabel("tilt (deg)")
    axes[1].plot(t, log[:, 2], label="left")
    axes[1].plot(t, log[:, 3], label="right")
    axes[1].set_ylabel("wheel vel (rad/s)")
    axes[1].legend()
    axes[2].plot(t, log[:, 4])
    axes[2].set_ylabel("cmd")
    axes[2].set_xlabel("time (s)")
    for ax in axes:
        ax.grid(True, alpha=0.3)
    fig.suptitle("BalanceBot baseline run")
    fig.tight_layout()
    fig.savefig(OUT_PATH, dpi=150)
    print(f"saved to {OUT_PATH}")
    plt.show()


if __name__ == "__main__":
    main()
