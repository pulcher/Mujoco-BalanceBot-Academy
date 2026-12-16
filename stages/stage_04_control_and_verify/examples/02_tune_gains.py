"""Sub-stage 4.2 example: gain tuning workflow.

File-based version of the inline examples in
stages/stage_04_control_and_verify/substages/02_tune_gains.md.

Run a single trial::

    python stages/stage_04_control_and_verify/examples/02_tune_gains.py 10 0 2

Or sweep the candidate gain sets from the walkthrough::

    python stages/stage_04_control_and_verify/examples/02_tune_gains.py --sweep
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np

from src.controllers.pid import PID
from src.simulations.balance_bot_env import BalanceBotEnv

STEPS = 5000
CANDIDATES = [
    (5, 0, 0), (10, 0, 0), (10, 0, 2), (10, 0.5, 2), (15, 0.2, 4),
]


def run_trial(kp, ki, kd):
    """Run one gain set; return (survival_s, max_tilt_deg, fell)."""
    env = BalanceBotEnv()
    dt = env.model.opt.timestep
    controller = PID(kp, ki, kd)

    obs = env.reset()
    max_tilt = abs(obs[0])
    for i in range(STEPS):
        cmd = float(np.clip(controller.update(obs[0], dt), -10.0, 10.0))
        obs, done, _ = env.step([cmd, cmd])
        max_tilt = max(max_tilt, abs(obs[0]))
        if done:
            return i * dt, np.rad2deg(max_tilt), True
    return STEPS * dt, np.rad2deg(max_tilt), False


def main():
    if "--sweep" in sys.argv:
        for kp, ki, kd in CANDIDATES:
            survival, max_tilt, fell = run_trial(kp, ki, kd)
            status = f"fell at {survival:.2f} s" if fell \
                else f"survived {survival:.2f} s"
            print(f"kp={kp} ki={ki} kd={kd} -> {status}, "
                  f"max tilt {max_tilt:.1f} deg")
        return

    if len(sys.argv) < 4:
        print(__doc__)
        return
    kp, ki, kd = (float(x) for x in sys.argv[1:4])
    survival, max_tilt, fell = run_trial(kp, ki, kd)
    print(f"kp={kp} ki={ki} kd={kd} -> survival {survival:.2f} s, "
          f"max tilt {max_tilt:.1f} deg")


if __name__ == "__main__":
    main()
