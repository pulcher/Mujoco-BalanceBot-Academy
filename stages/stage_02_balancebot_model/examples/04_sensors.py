"""Sub-stage 2.4 example: verify sensors and sensordata.

File-based version of the inline `python -c` command in
stages/stage_02_balancebot_model/substages/04_sensors.md. Headless —
prints sensor names, dims, and the raw sensordata vector.

Run from anywhere::

    python stages/stage_02_balancebot_model/examples/04_sensors.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "balance_bot" / "balance_bot.xml"))

print("sensors:", model.nsensor)
print([mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_SENSOR, i)
       for i in range(model.nsensor)])
print("sensor_dim:", model.sensor_dim)

data = mujoco.MjData(model)
mujoco.mj_forward(model, data)
print("sensordata:", data.sensordata)
