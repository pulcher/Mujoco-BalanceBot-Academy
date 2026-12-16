"""Sub-stage 3.1 example: baseline BalanceBot simulation.

File-based version of the inline examples in
stages/stage_03_simulate_and_observe/substages/01_baseline_simulation.md.
Default runs headless for a fixed number of steps; --viewer opens
the interactive viewer; --env uses the BalanceBotEnv wrapper.

Run from anywhere::

    python stages/stage_03_simulate_and_observe/examples/01_baseline_simulation.py
    python stages/stage_03_simulate_and_observe/examples/01_baseline_simulation.py --viewer
    python stages/stage_03_simulate_and_observe/examples/01_baseline_simulation.py --env
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

STEPS = 1000  # 2 s at the default 0.002 s timestep
MODEL_PATH = ROOT / "models" / "balance_bot" / "balance_bot.xml"


def run_viewer():
    import mujoco
    import mujoco.viewer

    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    data = mujoco.MjData(model)
    mujoco.viewer.launch(model, data)


def run_headless():
    import mujoco

    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    data = mujoco.MjData(model)
    for _ in range(STEPS):
        mujoco.mj_step(model, data)
    print(f"completed {STEPS} steps "
          f"({STEPS * model.opt.timestep:.1f} s simulated)")


def run_env():
    from src.simulations.balance_bot_env import BalanceBotEnv

    env = BalanceBotEnv()
    obs = env.reset()
    for _ in range(500):
        obs, done, _ = env.step([0.0, 0.0])
        if done:
            break
    print("final tilt (rad):", obs[0])


def main():
    if "--viewer" in sys.argv:
        run_viewer()
    elif "--env" in sys.argv:
        run_env()
    else:
        run_headless()


if __name__ == "__main__":
    main()
