"""Sub-stage 1.2 example: rolling ball.

File-based version of the inline example in
stages/stage_01_foundations/substages/02_rolling_ball.md — gives the
ball an initial position and velocity, like the `keyframe` shown
there. Uses `mujoco.viewer.launch`, the full Simulate GUI — pause,
run, and reset all work. Note: reset restores the start pose but not
the initial velocity (qvel always resets to zero).

Run from anywhere::

    python stages/stage_01_foundations/examples/02_rolling_ball.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path(
    str(ROOT / "models" / "foundations" / "rolling_ball.xml"))
data = mujoco.MjData(model)

# Freejoint qpos = [x y z qw qx qy qz], qvel = [vx vy vz wx wy wz].
# Start the ball 0.5 m up, moving forward and spinning. qpos0 makes
# the viewer's reset button restore this pose.
model.qpos0[:] = [0, 0, 1.5, 1, 0, 0, 0]
data.qpos[:] = model.qpos0
data.qvel[:] = [0.8, 0, -2.5, 0, 0, 4]
mujoco.mj_forward(model, data)

mujoco.viewer.launch(model, data)
