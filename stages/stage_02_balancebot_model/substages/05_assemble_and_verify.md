# Sub-stage 2.5: Assemble and Verify

Combine everything, run the model headless, and confirm it satisfies
the Stage 2 completion criteria.

Estimated time: 60 minutes.

## What you will create

A complete `models/balance_bot/balance_bot.xml` that imports
`actuators.xml` and `sensors.xml`, plus notes documenting your
modeling choices.

## Final structure

Your `balance_bot.xml` should look roughly like:

```xml
<mujoco model="balance_bot">
  <worldbody>
    <light name="key" pos="0 0 3" dir="0 0 -1"/>
    <geom name="floor" type="plane" size="0 0 0.1"
          rgba="0.8 0.8 0.8 1"/>

    <body name="chassis" pos="0 0 0.13">
      <freejoint/>
      <geom name="chassis_geom" type="box"
            size="0.15 0.05 0.03" mass="0.5" rgba="0.2 0.6 0.9 1"/>
      <site name="imu_site" pos="0 0 0" size="0.005" rgba="1 0 0 1"/>

      <body name="left_wheel" pos="0 0.08 -0.08">
        <joint name="left_wheel" type="hinge" axis="0 1 0" damping="0.01"/>
        <geom name="left_wheel_geom" type="cylinder"
              fromto="0 -0.025 0 0 0.025 0" size="0.05" mass="0.1"
              rgba="0.15 0.15 0.15 1" friction="1.0 0.005 0.0001"/>
      </body>
      <!-- right_wheel mirrors this -->
    </body>
  </worldbody>

  <include file="actuators.xml"/>
  <include file="sensors.xml"/>
</mujoco>
```

## Verification checklist

Run each of these and record the output in NOTES.md:

```powershell
# 1. Model loads and reports expected sizes
python -c "import mujoco; \
m = mujoco.MjModel.from_xml_path('models/balance_bot/balance_bot.xml'); \
print('bodies', m.nbody, 'joints', m.njnt, 'dof', m.nv, 'act', m.nu, 'sensor', m.nsensor)"
# Expect roughly: bodies 4, joints 3, dof 8, act 2, sensor 6+

# 2. Steps 100 times without NaN
python -c "import mujoco, numpy as np; \
m = mujoco.MjModel.from_xml_path('models/balance_bot/balance_bot.xml'); \
d = mujoco.MjData(m); \
[mujoco.mj_step(m, d) for _ in range(100)]; \
assert np.isfinite(d.qpos).all(); print('stable')"

# 3. Viewer check
python -c "import mujoco, mujoco.viewer; \
m = mujoco.MjModel.from_xml_path('models/balance_bot/balance_bot.xml'); \
d = mujoco.MjData(m); mujoco.viewer.launch_passive(m, d)"
```

## Run from a file (optional)

Prefer a file over the inline commands? The same checks are in
[`examples/05_assemble_and_verify.py`](../examples/05_assemble_and_verify.py).
From the repo root:

```powershell
python stages/stage_02_balancebot_model/examples/05_assemble_and_verify.py
python stages/stage_02_balancebot_model/examples/05_assemble_and_verify.py --viewer
```

`--viewer` adds the interactive viewer check after the headless ones.

## What "done" looks like

- Model loads; `nu == 2`, `nsensor >= 5`, `nv == 8`.
- 100+ steps produce finite state (the bot will fall over — that is
  OK and expected without a controller).
- In the viewer you can see chassis, two wheels, the red IMU site,
  and the floor grid.
- NOTES.md records: dimensions, masses, joint axes, gear/ctrlrange
  choices, sensor list, and the freejoint simplification.

## Common errors

| Symptom | Likely cause |
|---|---|
| `XML parse error` near include | `actuators.xml`/`sensors.xml` has content outside `<mujoco>` root |
| `mass and inertia ... must be larger than mjMINVAL` | A body with a joint but no geom — every moving body needs at least one geom |
| `Unknown joint/actuator/sensor name` | Name mismatch between `joint="..."` references and joint `name=` attributes |
| `An include file is missing` | `<include>` path is relative to `balance_bot.xml`, not the CWD |
| Wheels don't touch floor | Chassis `pos` z or wheel `pos` z offset doesn't equal wheel radius |

## Documentation references

- [XML reference: include](https://mujoco.readthedocs.io/en/stable/XMLreference.html#include)
- [Troubleshooting / common errors](https://mujoco.readthedocs.io/en/stable/troubleshooting.html)
- [Modeling guide](https://mujoco.readthedocs.io/en/stable/modeling.html)

## Verify against Stage 2 completion criteria

- [ ] Model loads and runs in MuJoCo.
- [ ] Chassis, wheels, joints, and contact geometry are represented.
- [ ] `data.ctrl` (2 wheel commands) and `data.sensordata`
  (tilt/gyro/wheel feedback) are exposed for later stages.
- [ ] `tests/test_mujoco_models.py` passes for `balance_bot.xml`
  (`python -m pytest tests/test_mujoco_models.py -q`).
