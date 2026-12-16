"""Sub-stage 1.1 example: falling box.

File-based version of the inline `python -c` command in
stages/stage_01_foundations/substages/01_falling_box.md. Uses
`mujoco.viewer.launch`, the full Simulate GUI — pause, run, and
reset all work.

Run from anywhere::

    python stages/stage_01_foundations/examples/01_falling_box.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "foundations" / "falling_box.xml"))
data = mujoco.MjData(model)

mujoco.viewer.launch(model, data)
