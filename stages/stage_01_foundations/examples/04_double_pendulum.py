"""Sub-stage 1.4 example: double pendulum.

File-based version of the inline example in
stages/stage_01_foundations/substages/04_double_pendulum.md — lists
the joint order, then displaces the shoulder so the coupled motion
is visible. Uses `mujoco.viewer.launch`, the full Simulate GUI —
pause, run, and reset all work, and reset restores the displaced
angle via `model.qpos0`.

Run from anywhere::

    python stages/stage_01_foundations/examples/04_double_pendulum.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "foundations" / "double_pendulum.xml"))

for i in range(model.njnt):
    print(i, mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, i))

data = mujoco.MjData(model)
model.qpos0[0] = 0.4  # shoulder angle
data.qpos[:] = model.qpos0
mujoco.mj_forward(model, data)

mujoco.viewer.launch(model, data)
