"""Minimal BalanceBot simulation environment.

Wraps the MJCF model in `models/balance_bot/` with the small API the
simulation and control stages need: `reset()`, `step(action)`, and an
`observation` vector containing chassis tilt and wheel velocities.

This is a starter implementation. Stage 3 and Stage 4 sub-stages walk
through extending it (logging, plotting, disturbance injection).
"""

from pathlib import Path

import mujoco
import numpy as np

DEFAULT_MODEL = (
    Path(__file__).resolve().parents[2]
    / "models" / "balance_bot" / "balance_bot.xml"
)


class BalanceBotEnv:
    """Two-wheeled BalanceBot in MuJoCo.

    Expected model layout (see Stage 2 sub-stages):
      - a `chassis` body with a freejoint (6 DOF)
      - `left_wheel` / `right_wheel` hinge joints, actuated by motors
      - wheel joints appear first in `model.joint(name)` order used here
    """

    def __init__(self, model_path=None):
        path = Path(model_path) if model_path else DEFAULT_MODEL
        self.model = mujoco.MjModel.from_xml_path(str(path))
        self.data = mujoco.MjData(self.model)

        self.chassis_id = mujoco.mj_name2id(
            self.model, mujoco.mjtObj.mjOBJ_BODY, "chassis")
        self.wheel_joints = [
            mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_JOINT, name)
            for name in ("left_wheel", "right_wheel")
        ]
        if self.chassis_id < 0 or any(j < 0 for j in self.wheel_joints):
            raise ValueError(
                "Model must define 'chassis' body and "
                "'left_wheel'/'right_wheel' joints"
            )

        self.n_wheels = len(self.wheel_joints)

    # -- state helpers -------------------------------------------------

    @property
    def tilt(self):
        """Chassis pitch angle in radians (0 = upright)."""
        quat = self.data.xquat[self.chassis_id]
        w, x, y, z = quat
        # pitch about the y axis
        sinp = 2.0 * (w * y - z * x)
        return float(np.arcsin(np.clip(sinp, -1.0, 1.0)))

    @property
    def wheel_velocities(self):
        """Angular velocity of each wheel joint (rad/s)."""
        return np.array([
            self.data.qvel[self.model.jnt_dofadr[j]]
            for j in self.wheel_joints
        ])

    @property
    def observation(self):
        """[tilt, left_wheel_vel, right_wheel_vel] in rad / rad/s."""
        return np.concatenate(([self.tilt], self.wheel_velocities))

    # -- gym-style API --------------------------------------------------

    def reset(self, tilt=0.0):
        """Reset to upright, optionally with an initial pitch tilt."""
        mujoco.mj_resetData(self.model, self.data)
        if tilt != 0.0:
            joint_id = int(self.model.body_jntadr[self.chassis_id])
            if (self.model.body_jntnum[self.chassis_id] == 0
                    or self.model.jnt_type[joint_id] != mujoco.mjtJoint.mjJNT_FREE):
                raise ValueError("Chassis must have a free joint to reset with tilt")
            qpos_adr = int(self.model.jnt_qposadr[joint_id])
            self.data.qpos[qpos_adr + 3:qpos_adr + 7] = [
                np.cos(tilt / 2.0), 0.0, np.sin(tilt / 2.0), 0.0
            ]
            mujoco.mj_forward(self.model, self.data)
        return self.observation.copy()

    def step(self, action):
        """Apply wheel motor commands [left, right] and advance one step.

        Returns (observation, done, info). `done` is True when the
        chassis has fallen past 30 degrees or left the floor bounds.
        """
        action = np.asarray(action, dtype=float)
        if action.shape != (self.n_wheels,):
            raise ValueError(f"action must have shape ({self.n_wheels},)")
        self.data.ctrl[:self.n_wheels] = action
        mujoco.mj_step(self.model, self.data)

        pos = self.data.xpos[self.chassis_id]
        done = abs(self.tilt) > np.deg2rad(30) or abs(pos[0]) > 5.0
        return self.observation.copy(), done, {}
