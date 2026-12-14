# MuJoCo Architecture

How MuJoCo itself is structured, as used in this course.

## Core objects

- **`mjModel`** — the compiled, immutable description of the robot:
  bodies, joints, geoms, actuators, sensors, and solver parameters.
  Created once via `MjModel.from_xml_path()`.
- **`mjData`** — the mutable simulation state: `qpos`, `qvel`,
  `ctrl`, `sensordata`, body positions (`xpos`, `xquat`), etc.
  Created via `MjData(model)`.
- **`mj_step(model, data)`** — advances the simulation one timestep
  (`model.opt.timestep`, default 2 ms). It internally runs the full
  pipeline: forward kinematics → forces → constraint solver →
  integration.

## The simulation loop

```python
for _ in range(steps):
    data.ctrl[:] = controller.command(obs)   # set inputs FIRST
    mujoco.mj_step(model, data)               # then integrate
    obs = read_sensors(model, data)           # then observe
```

Order matters: `ctrl` must be written before `mj_step`; sensor and
state values are meaningful after it.

## MJCF → model mapping

| MJCF element | Lands in |
|---|---|
| `<body>` + `<joint>` | kinematic tree → `qpos`/`qvel` DOF |
| `<geom>` | collision shapes + mass/inertia |
| `<actuator>` | `nu` inputs, driven by `data.ctrl` |
| `<sensor>` | `sensordata` vector (`sensor_adr`/`sensor_dim`) |
| `<include>` | file composition at parse time |

## Kinematics vs dynamics

- `mj_forward` recomputes positions/forces without advancing time —
  needed after you manually edit `qpos`.
- `mj_step` = `mj_forward` + integration. Don't call `mj_forward`
  every loop iteration; it's redundant.

## Coordinates

MJCF uses **local frames**: a body's `pos`/`quat` and its geoms'
`fromto`/`pos` are relative to its parent body. Joints define how a
body moves relative to its parent — this is why nesting wheel bodies
inside the chassis makes them follow chassis motion.

## References

- [Modeling guide](https://mujoco.readthedocs.io/en/stable/modeling.html)
- [Computation pipeline](https://mujoco.readthedocs.io/en/stable/computation/index.html)
- [Python API](https://mujoco.readthedocs.io/en/stable/python.html)
