# Sub-stage 2.1: Chassis and Wheel Geometry

Define the BalanceBot's bodies and collision geoms: a chassis block
with two wheels. This sub-stage produces a model that loads and can
be viewed, but does not yet balance (no joints or actuators yet).

Estimated time: 90 minutes.

## What you will create

The `<worldbody>` section of
`models/balance_bot/balance_bot.xml` — chassis body, two wheel
bodies, and their geoms.

## Design decisions to record in NOTES.md

Before writing XML, decide and note:

- **Coordinate convention.** We use X = forward, Y = left, Z = up.
  The robot balances in the pitch plane (rotation about Y).
- **Dimensions.** Wheel radius, track width (distance between wheel
  centers), chassis size. Reasonable starter values: wheel radius
  0.05 m, track 0.16 m, chassis 0.30 × 0.10 × 0.06 m.
- **Mass.** Chassis ~0.5 kg, wheels ~0.1 kg each. Mass matters for
  tuning later — write it down.

## Walkthrough

### 1. World and chassis

```xml
<mujoco model="balance_bot">
  <asset>
    <texture name="floor_grid" type="2d" builtin="checker"
             rgb1="0.88 0.90 0.92" rgb2="0.72 0.76 0.80"
             width="512" height="512"/>
    <material name="floor_grid" texture="floor_grid"
              texrepeat="2 2" texuniform="true"/>
  </asset>
  <worldbody>
    <light name="key" pos="0 0 3" dir="0 0 -1"/>
    <geom name="floor" type="plane" size="0 0 0.1"
          material="floor_grid"/>

    <body name="chassis" pos="0 0 0.13">
      <freejoint/>
      <geom name="chassis_geom" type="box"
            size="0.15 0.05 0.03" mass="0.5"
            rgba="0.2 0.6 0.9 1"/>
```

- The subtle checker texture on the floor provides a visual reference
  for motion; it does not change contact or friction.
- `pos="0 0 0.13"` puts the chassis center 13 cm up — high enough
  that the wheels (added next) reach the floor.
- `<freejoint/>` gives the chassis all 6 DOF. This is a deliberate
  simplification: a real balance bot constrains some motions, but the
  free chassis keeps the model easy to build and debug. Note it in
  NOTES.md as a modeling assumption.
- Box `size` = half extents, so this chassis is 30 × 10 × 6 cm.

### 2. Wheel bodies as children of the chassis

Still inside `<body name="chassis">`, after the chassis geom:

```xml
      <body name="left_wheel" pos="0 0.08 -0.08">
        <geom name="left_wheel_geom" type="cylinder"
              fromto="0 -0.025 0 0 0.025 0" size="0.05"
              mass="0.1" rgba="0.15 0.15 0.15 1"/>
      </body>

      <body name="right_wheel" pos="0 -0.08 -0.08">
        <geom name="right_wheel_geom" type="cylinder"
              fromto="0 -0.025 0 0 0.025 0" size="0.05"
              mass="0.1" rgba="0.15 0.15 0.15 1"/>
      </body>
    </body>
  </worldbody>
</mujoco>
```

- Wheels are **children of the chassis**, so they inherit its motion —
  exactly like the lower arm in the double pendulum.
- `pos="0 ±0.08 -0.08"`: 8 cm to either side (track width 16 cm) and
  8 cm below chassis center → wheel centers at z = 0.05 m, matching
  the 5 cm wheel radius so they touch the floor.
- `fromto="0 -0.025 0 0 0.025 0"` makes the cylinder's axis run along
  Y — the wheel axle. `size="0.05"` is the wheel radius.

## Run from a file (optional)

Prefer a file over the inline command? The same example is in
[`examples/01_chassis_and_wheels.py`](../examples/01_chassis_and_wheels.py).
From the repo root:

```powershell
python stages/stage_02_balancebot_model/examples/01_chassis_and_wheels.py
```

## What it should look like

```powershell
python -c "import mujoco, mujoco.viewer; \
m = mujoco.MjModel.from_xml_path('models/balance_bot/balance_bot.xml'); \
d = mujoco.MjData(m); mujoco.viewer.launch_passive(m, d)"
```

A blue chassis block hovering with a dark cylinder wheel on each
side, all just above the floor. The whole assembly is one rigid
clump — wheels cannot spin yet (joints come in sub-stage 2.2).

## Try it

- Nudge `pos` values and watch the wheels intersect or float above
  the floor in the viewer.
- Change `mass` values and check `data.body_mass` in Python.

## Documentation references

- [XML reference: body](https://mujoco.readthedocs.io/en/stable/XMLreference.html#body)
- [XML reference: geom](https://mujoco.readthedocs.io/en/stable/XMLreference.html#geom)
  — `cylinder`, `fromto`, `size`, `mass`.
- [Modeling: mass and inertia](https://mujoco.readthedocs.io/en/stable/modeling.html#mass)
  — how MuJoCo computes inertia from geoms.

## Verify

- [ ] Model loads and the viewer shows chassis + two wheels.
- [ ] Wheels touch (or nearly touch) the floor plane.
- [ ] Dimensions and masses are recorded in NOTES.md.
