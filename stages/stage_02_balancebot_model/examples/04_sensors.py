"""Sub-stage 2.4 example: verify sensors and view live sensor data.

File-based version of the inline `python -c` command in
stages/stage_02_balancebot_model/substages/04_sensors.md. Prints sensor
names, dimensions, and labeled readings after initial contact settles,
then opens the full Simulate viewer. Press F4 to show the live sensor
plot.

Run from anywhere::

    python stages/stage_02_balancebot_model/examples/04_sensors.py
"""

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "balance_bot" / "balance_bot.xml"))

print("sensors:", model.nsensor)
print([mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_SENSOR, i)
       for i in range(model.nsensor)])
print("sensor_dim:", model.sensor_dim)

data = mujoco.MjData(model)
for _ in range(100):
    mujoco.mj_step(model, data)
mujoco.mj_forward(model, data)


def sensor_values(name):
    sensor_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_SENSOR, name)
    if sensor_id < 0:
        raise ValueError(f"Required sensor {name!r} is missing from the model")
    address = int(model.sensor_adr[sensor_id])
    dimension = int(model.sensor_dim[sensor_id])
    return data.sensordata[address:address + dimension]


def rounded(values):
    return [round(float(value), 4) for value in values]


def sensor_scalar(name):
    return round(float(sensor_values(name)[0]), 4)


quat = sensor_values("chassis_quat")
gyro = sensor_values("chassis_gyro")
pitch_sine = 2 * (quat[0] * quat[2] - quat[1] * quat[3])
pitch_deg = math.degrees(math.asin(max(-1.0, min(1.0, pitch_sine))))

print("Readings after 100 steps (0.2 s; the viewer starts from here):")
print("  chassis_quat [w, x, y, z] (unitless):",
      rounded(quat))
print("  estimated chassis pitch about Y (degrees):", round(pitch_deg, 2))
print("  chassis_gyro [x, y, z] (rad/s):",
      rounded(gyro))
print("  left_wheel_pos (rad):", sensor_scalar("left_wheel_pos"))
print("  right_wheel_pos (rad):", sensor_scalar("right_wheel_pos"))
print("  left_wheel_vel (rad/s):", sensor_scalar("left_wheel_vel"))
print("  right_wheel_vel (rad/s):", sensor_scalar("right_wheel_vel"))

if mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_SENSOR, "accel") >= 0:
    print("  accel [x, y, z] (m/s^2, proper acceleration):",
          rounded(sensor_values("accel")))

mujoco.viewer.launch(model, data)
