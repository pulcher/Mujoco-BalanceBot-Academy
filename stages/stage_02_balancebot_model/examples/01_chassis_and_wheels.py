"""Sub-stage 2.1 example: chassis and wheels.

File-based version of the inline `python -c` command in
stages/stage_02_balancebot_model/substages/01_chassis_and_wheels.md.
Uses `mujoco.viewer.launch`, the full Simulate GUI — pause, run,
and reset all work.

Run from anywhere::

    python stages/stage_02_balancebot_model/examples/01_chassis_and_wheels.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "balance_bot" / "balance_bot.xml"))
data = mujoco.MjData(model)

mujoco.viewer.launch(model, data)
