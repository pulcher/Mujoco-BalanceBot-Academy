"""Sub-stage 3.2 example: record state and sensor data.

File-based version of the inline example in
stages/stage_03_simulate_and_observe/substages/02_record_state.md —
logs [t, tilt, wheel_vel_l, wheel_vel_r, cmd] per step and saves to
logs/balance_bot_baseline.npy.

Run from anywhere::

    python stages/stage_03_simulate_and_observe/examples/02_record_state.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np

from src.simulations.balance_bot_env import BalanceBotEnv

STEPS = 2000
LOG_PATH = ROOT / "logs" / "balance_bot_baseline.npy"


def main():
    env = BalanceBotEnv()
    obs = env.reset()

    log = np.zeros((STEPS, 5))  # t, tilt, wheel_vel_l, wheel_vel_r, cmd

    for i in range(STEPS):
        cmd = np.array([0.0, 0.0])  # open loop for now
        obs, done, _ = env.step(cmd)
        t = i * env.model.opt.timestep
        log[i] = [t, obs[0], obs[1], obs[2], cmd[0]]
        if done:
            log = log[:i + 1]
            break

    LOG_PATH.parent.mkdir(exist_ok=True)
    np.save(LOG_PATH, log)
    print(f"logged {len(log)} steps, final tilt = {log[-1, 1]:.2f} rad")
    print(f"saved to {LOG_PATH}")


if __name__ == "__main__":
    main()
