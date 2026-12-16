"""Sub-stage 2.2 example: verify wheel joints and contact setup.

File-based version of the inline `python -c` command in
stages/stage_02_balancebot_model/substages/02_joints_and_contact.md.
Headless — prints joint names, DOF count, and wheel friction.

Run from anywhere::

    python stages/stage_02_balancebot_model/examples/02_joints_and_contact.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "balance_bot" / "balance_bot.xml"))

print("joints:", model.njnt, "dof:", model.nv)
print([mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, i)
       for i in range(model.njnt)])

for name in ("left_wheel_geom", "right_wheel_geom"):
    gid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, name)
    print(name, "friction:", model.geom_friction[gid],
          "condim:", model.geom_condim[gid])
