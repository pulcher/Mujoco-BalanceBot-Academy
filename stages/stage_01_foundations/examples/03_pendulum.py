"""Sub-stage 1.3 example: pendulum.

File-based version of the inline example in
stages/stage_01_foundations/substages/03_pendulum.md — starts the
hinge displaced so the rod swings. Uses `mujoco.viewer.launch`, the
full Simulate GUI — pause, run, and reset all work, and reset
restores the displaced angle via `model.qpos0`.

Run from anywhere::

    python stages/stage_01_foundations/examples/03_pendulum.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "foundations" / "pendulum.xml"))
data = mujoco.MjData(model)

model.qpos0[0] = 0.5  # hinge angle: ~29 degrees from hanging straight down
data.qpos[:] = model.qpos0
mujoco.mj_forward(model, data)

mujoco.viewer.launch(model, data)
