"""Sub-stage 2.5 example: assemble-and-verify checks.

File-based version of the three inline `python -c` commands in
stages/stage_02_balancebot_model/substages/05_assemble_and_verify.md.
Runs the headless checks; pass --viewer for the interactive check.

Run from anywhere::

    python stages/stage_02_balancebot_model/examples/05_assemble_and_verify.py
    python stages/stage_02_balancebot_model/examples/05_assemble_and_verify.py --viewer
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco
import mujoco.viewer
import numpy as np

MODEL_PATH = ROOT / "models" / "balance_bot" / "balance_bot.xml"


def main():
    viewer = "--viewer" in sys.argv

    # 1. Model loads and reports expected sizes
    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    print("bodies", model.nbody, "joints", model.njnt, "dof",
          model.nv, "act", model.nu, "sensor", model.nsensor)
    # Expect roughly: bodies 4, joints 3, dof 8, act 2, sensor 6+

    # 2. Steps 100 times without NaN
    data = mujoco.MjData(model)
    for _ in range(100):
        mujoco.mj_step(model, data)
    assert np.isfinite(data.qpos).all()
    print("stable")

    # 3. Viewer check
    if viewer:
        mujoco.viewer.launch(model, data)


if __name__ == "__main__":
    main()
