# Sub-stage 1.1: Falling Box

Build the simplest possible dynamic model: a box that drops under
gravity and lands on a floor. This introduces `worldbody`, `body`,
`freejoint`, `geom`, and the plane floor.

Estimated time: 45 minutes.

## What you will create

`models/foundations/falling_box.xml` — a complete MJCF file.

## MJCF background

Every MJCF file has one root `<mujoco>` element containing sections
like `<worldbody>` (the kinematic tree), `<actuator>`, and
`<sensor>`. `<worldbody>` always contains the implicit `world` body;
everything else hangs off it. Bodies nest to form a tree, and each
body can carry `joint` and `geom` elements.

## Walkthrough

### 1. Skeleton and floor

```xml
<mujoco model="falling_box">
  <worldbody>
    <light name="key" pos="0 0 3" dir="0 0 -1"/>
    <geom name="floor" type="plane" size="0 0 0.1"
          rgba="0.8 0.8 0.8 1"/>
  </worldbody>
</mujoco>
```

- `<light>` is optional but makes the viewer output readable.
- The floor is a `geom` attached directly to `worldbody` — it has no
  body of its own and never moves. `type="plane"` is infinite; the
  three `size` values only affect the grid visualization.

### 2. Add the box body

```xml
    <body name="box" pos="0 0 1">
      <freejoint/>
      <geom name="box_geom" type="box" size="0.1 0.1 0.1"
            mass="1" rgba="0.2 0.6 0.9 1"/>
    </body>
```

- `pos="0 0 1"` places the body 1 m above the floor.
- `<freejoint/>` gives the body all 6 degrees of freedom (3
  translation + 3 rotation), so it can fall and tumble.
- `size` for a box geom is the **half-extents** (0.1 m → 20 cm cube).
- `mass="1"` sets the geom's mass directly in kg.

### 3. Run it

```powershell
python -c "import mujoco, mujoco.viewer; \
m = mujoco.MjModel.from_xml_path('models/foundations/falling_box.xml'); \
d = mujoco.MjData(m); mujoco.viewer.launch_passive(m, d)"
```

Or use the repo helper:

```powershell
python scripts/verify_mujoco_smoke_test.py
```

## Run from a file (optional)

Prefer a file over the inline command? The same example is in
[`examples/01_falling_box.py`](../examples/01_falling_box.py). From
the repo root:

```powershell
python stages/stage_01_foundations/examples/01_falling_box.py
```

## What it should look like

- The viewer opens with a blue cube hovering 1 m above a gray floor.
- The cube falls, hits the floor, and settles. Its corners may dig in
  slightly — that is normal contact behavior.
- The smoke test prints a final height below 1.0 m.

## Try it

- Change `pos="0 0 1"` to `pos="0.5 0 2"` — the box falls off-center.
- Change `mass="1"` to `mass="10"` — same fall, but a heavier impact.
- Change `type="box"` to `type="sphere"` and `size="0.1"` — note that
  sphere `size` is a single radius.

## Documentation references

- [XML reference: body](https://mujoco.readthedocs.io/en/stable/XMLreference.html#body)
- [XML reference: joint](https://mujoco.readthedocs.io/en/stable/XMLreference.html#joint)
- [XML reference: geom](https://mujoco.readthedocs.io/en/stable/XMLreference.html#geom)
- [Modeling guide](https://mujoco.readthedocs.io/en/stable/modeling.html)
  — kinematic tree and degrees of freedom concepts.

## Verify

- [ ] `falling_box.xml` loads without errors.
- [ ] The box falls and comes to rest on the floor.
- [ ] You can explain what `freejoint` and `geom size` mean.
