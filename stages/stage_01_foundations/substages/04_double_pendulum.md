# Sub-stage 1.4: Double Pendulum (Stretch)

Combine two hinge joints in a parent-child body chain. This is the
same nesting pattern the BalanceBot uses: chassis body → wheel bodies
→ wheel hinge joints.

Estimated time: 45 minutes. Optional but recommended before Stage 2.

## What you will create

`models/foundations/double_pendulum.xml`

## Walkthrough

```xml
    <body name="upper_arm" pos="0 0 1.5">
      <joint name="shoulder" type="hinge" axis="0 1 0"/>
      <geom name="upper_geom" type="capsule" fromto="0 0 0 0 0 -0.5"
            size="0.04" mass="1" rgba="0.2 0.7 0.3 1"/>

      <body name="lower_arm" pos="0 0 -0.5">
        <joint name="elbow" type="hinge" axis="0 1 0"/>
        <geom name="lower_geom" type="capsule" fromto="0 0 0 0 0 -0.5"
              size="0.04" mass="1" rgba="0.8 0.3 0.3 1"/>
      </body>
    </body>
```

The crucial idea: **`lower_arm` is nested inside `upper_arm`**. Its
`pos="0 0 -0.5"` is relative to the upper arm's frame, so when the
shoulder rotates, the elbow pivot moves with it. Joints and geoms
always resolve in the parent body's local coordinates.

- `shoulder` hinge is at the upper arm's origin (`z = 1.5` m).
- `elbow` hinge is at the lower arm's origin, which sits 0.5 m below
  the shoulder along the upper arm.
- `qpos` now has two entries: `[shoulder_angle, elbow_angle]`.

## Run from a file (optional)

Prefer a file over copying the snippet? The same example — joint
listing plus a displaced shoulder angle — is in
[`examples/04_double_pendulum.py`](../examples/04_double_pendulum.py).
From the repo root:

```powershell
python stages/stage_01_foundations/examples/04_double_pendulum.py
```

## What it should look like

- Two rods hang vertically, red below green.
- Displace either joint (`d.qpos[0]` or `d.qpos[1]`) and the system
  shows chaotic-looking coupled motion — a good intuition builder for
  why balancing is hard.

## Try it

- Query joint names/addresses in Python to confirm ordering:

  ```python
  import mujoco
  m = mujoco.MjModel.from_xml_path("models/foundations/double_pendulum.xml")
  for i in range(m.njnt):
      print(i, mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, i))
  ```

- This name→index lookup is exactly what `src/simulations/balance_bot_env.py`
  uses to find `left_wheel` and `right_wheel` in Stage 3.

## Documentation references

- [Kinematic tree](https://mujoco.readthedocs.io/en/stable/modeling.html#kinematic-tree)
- [XML reference: body](https://mujoco.readthedocs.io/en/stable/XMLreference.html#body)
- [Python API: name lookup](https://mujoco.readthedocs.io/en/stable/python.html#name-lookup)

## Verify

- [ ] Both rods hang straight down at `qpos = 0`.
- [ ] Moving the shoulder moves the entire lower arm.
- [ ] You can explain parent/child body coordinates.
