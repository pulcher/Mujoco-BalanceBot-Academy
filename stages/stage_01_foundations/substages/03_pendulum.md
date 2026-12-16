# Sub-stage 1.3: Pendulum

Introduce the simplest constrained joint: a hinge. The pendulum can
rotate about one axis but cannot translate — this is the same joint
type the BalanceBot wheels will use.

Estimated time: 45 minutes.

## What you will create

`models/foundations/pendulum.xml`

## Walkthrough

```xml
<mujoco model="pendulum">
  <worldbody>
    <light name="key" pos="0 0 3" dir="0 0 -1"/>
    <geom name="floor" type="plane" size="0 0 0.1"
          rgba="0.8 0.8 0.8 1"/>

    <body name="pendulum" pos="0 0 1">
      <joint name="hinge" type="hinge" axis="0 1 0"/>
      <geom name="rod" type="capsule" fromto="0 0 0 0 0 -1"
            size="0.05" mass="1" rgba="0.2 0.7 0.3 1"/>
    </body>
  </worldbody>
</mujoco>
```

Key differences from the falling box:

- **No `freejoint`.** The `<joint type="hinge" axis="0 1 0"/>` allows
  rotation only about the body's local Y axis. The pivot point is the
  body's origin (`pos="0 0 1"`), which stays fixed in space.
- **`capsule` geom** is a cylinder with rounded ends. `fromto`
  gives the segment endpoints **in body-local coordinates**:
  `0 0 0` → `0 0 -1` means the rod hangs 1 m straight down from the
  pivot. `size="0.05"` is the radius.
- `axis="0 1 0"` is the rotation axis in the body's local frame —
  rotation about Y swings the rod in the X-Z plane.

### Give it a push

To see it swing, start it displaced. Add an initial joint angle via
`qpos` in Python:

```python
import mujoco, mujoco.viewer
m = mujoco.MjModel.from_xml_path("models/foundations/pendulum.xml")
d = mujoco.MjData(m)
d.qpos[0] = 0.5   # hinge angle: ~29 degrees from hanging straight down
mujoco.mj_forward(m, d)
mujoco.viewer.launch_passive(m, d)
```

`qpos[0]` is the hinge joint's angle because it is the model's first
(and only) joint.

## Run from a file (optional)

Prefer a file over copying the snippet? The same example is in
[`examples/03_pendulum.py`](../examples/03_pendulum.py). From the
repo root:

```powershell
python stages/stage_01_foundations/examples/03_pendulum.py
```

## What it should look like

- A green rod pivots at `z = 1` m and hangs straight down at rest.
- With `qpos[0] = 0.5` it starts swung out and oscillates like a
  pendulum, gradually losing energy to joint damping (default is
  small but nonzero).

## Try it

- Change `axis="0 1 0"` to `axis="0 0 1"` — the pendulum now swings in
  the X-Y plane instead.
- Add `damping="0.5"` to the joint — oscillations die out faster.
- Add `limited="true" range="-1.57 1.57"` to stop it rotating past
  horizontal.

## Documentation references

- [XML reference: joint](https://mujoco.readthedocs.io/en/stable/XMLreference.html#joint)
  — `type`, `axis`, `damping`, `limited`, `range`.
- [XML reference: geom](https://mujoco.readthedocs.io/en/stable/XMLreference.html#geom)
  — `capsule` and `fromto` semantics.
- [Kinematic tree](https://mujoco.readthedocs.io/en/stable/modeling.html#kinematic-tree)

## Verify

- [ ] The rod hangs motionless when `qpos` is zero.
- [ ] Setting `qpos[0]` produces a swinging motion.
- [ ] You can explain why the pivot stays fixed (hinge = 1 rotation DOF).
