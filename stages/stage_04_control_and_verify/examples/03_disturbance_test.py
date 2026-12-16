"""Sub-stage 4.3 example: disturbance and recovery test.

File-based version of the inline example in
stages/stage_04_control_and_verify/substages/03_disturbance_test.md —
resets with an initial tilt and reports whether the controller
recovers (|tilt| < 5 deg) before falling.

Run from anywhere (gains are kp ki kd; defaults match 4.2's sweep)::

    python stages/stage_04_control_and_verify/examples/03_disturbance_test.py 10 0.5 2
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np

from src.controllers.pid import PID
from src.simulations.balance_bot_env import BalanceBotEnv

STEPS = 5000
RECOVERY_THRESHOLD = np.deg2rad(5)
DISTURBANCE_TILT = 0.15  # ~8.6 degrees, per the walkthrough


def run_trial(kp, ki, kd, disturbance="tilt"):
    env = BalanceBotEnv()
    dt = env.model.opt.timestep
    ctrl = PID(kp, ki, kd)
    obs = env.reset(tilt=DISTURBANCE_TILT if disturbance == "tilt" else 0.0)

    recovered_at = None
    for i in range(STEPS):
        cmd = float(np.clip(ctrl.update(obs[0], dt), -10, 10))
        obs, done, _ = env.step([cmd, cmd])
        t = i * dt
        if recovered_at is None and abs(obs[0]) < RECOVERY_THRESHOLD:
            recovered_at = t
        if done:
            return {"fell": True, "recovered_at": recovered_at}
    return {"fell": False, "recovered_at": recovered_at}


def main():
    gains = [float(x) for x in sys.argv[1:4]] or [10.0, 0.5, 2.0]
    result = run_trial(*gains)
    if result["fell"]:
        rec = result["recovered_at"]
        print(f"gains {gains}: FELL"
              + (f" (recovered at {rec:.2f} s first)" if rec else ""))
    else:
        print(f"gains {gains}: survived; "
              f"recovered at {result['recovered_at']:.2f} s")


if __name__ == "__main__":
    main()
