"""Sub-stage 2.3 example: verify actuators, then open-loop drive.

File-based version of the inline examples in
stages/stage_02_balancebot_model/substages/03_actuators.md — prints
the actuator list, then runs the viewer with both wheels commanded.
Uses `mujoco.viewer.launch`, the full Simulate GUI — pause, run,
and reset all work. Try `data.ctrl[:] = [0.01, -0.01]` for a spin.

Run from anywhere::

    python stages/stage_02_balancebot_model/examples/03_actuators.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "balance_bot" / "balance_bot.xml"))

print("actuators:", model.nu)
print([mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
       for i in range(model.nu)])

data = mujoco.MjData(model)
data.ctrl[:] = [0.01, 0.01]  # both wheels same command
mujoco.mj_forward(model, data)

mujoco.viewer.launch(model, data)
