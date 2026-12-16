"""Sub-stage 4.1 example: PID-controlled BalanceBot.

File-based version of the inline example in
stages/stage_04_control_and_verify/substages/01_connect_controller.md.
Headless — prints the step at which the bot falls. Gains default to
the walkthrough values; override with --kp/--ki/--kd.

Run from anywhere::

    python stages/stage_04_control_and_verify/examples/01_connect_controller.py
    python stages/stage_04_control_and_verify/examples/01_connect_controller.py --kp 10 --kd 2
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np

from src.controllers.pid import PID
from src.simulations.balance_bot_env import BalanceBotEnv

STEPS = 5000


def arg_value(flag, default):
    return float(sys.argv[sys.argv.index(flag) + 1]) \
        if flag in sys.argv else default


def main():
    kp = arg_value("--kp", 5.0)
    ki = arg_value("--ki", 0.0)
    kd = arg_value("--kd", 1.0)

    env = BalanceBotEnv()
    dt = env.model.opt.timestep
    controller = PID(kp, ki, kd)

    obs = env.reset()
    for i in range(STEPS):
        cmd = controller.update(obs[0], dt)
        cmd = float(np.clip(cmd, -10.0, 10.0))  # respect ctrlrange
        obs, done, _ = env.step([cmd, cmd])
        if done:
            print(f"fell at step {i} ({i * dt:.2f} s) "
                  f"with gains kp={kp} ki={ki} kd={kd}")
            return
    print(f"survived {STEPS} steps ({STEPS * dt:.2f} s) "
          f"with gains kp={kp} ki={ki} kd={kd}")


if __name__ == "__main__":
    main()
