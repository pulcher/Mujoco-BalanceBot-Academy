# Sub-stage 1.2: Rolling Ball

Same skeleton as the falling box, but a sphere instead of a cube.
This isolates the difference between geom `type` values and shows how
shape affects contact behavior.

Estimated time: 30 minutes.

## What you will create

`models/foundations/rolling_ball.xml`

## Walkthrough

Start from the falling-box file and change two things:

```xml
    <body name="ball" pos="0 0 1">
      <freejoint/>
      <geom name="ball_geom" type="sphere" size="0.1"
            mass="1" rgba="0.9 0.4 0.2 1"/>
    </body>
```

- `type="sphere"` takes a **single** `size` value: the radius in
  meters. (Box takes three half-extents; capsule takes radius +
  half-length via `fromto`.)
- Everything else — `freejoint`, `pos`, `mass` — works exactly as in
  the falling box.

## Run from a file (optional)

Prefer a file over editing `qvel` by hand? The same example — ball
dropped with an initial velocity — is in
[`examples/02_rolling_ball.py`](../examples/02_rolling_ball.py). From
the repo root:

```powershell
python stages/stage_01_foundations/examples/02_rolling_ball.py
```

## What it should look like

- An orange sphere falls 1 m and bounces/rolls on the floor.
- Because a sphere contacts the floor at a single point, it keeps
  rolling after landing instead of settling flat like the box.

## Try it

- Give the ball an initial velocity by adding a `keyframe` (see the
  [keyframe docs](https://mujoco.readthedocs.io/en/stable/XMLreference.html#key)):

  ```xml
  <keyframe>
    <key name="roll"
         qpos="0 0 1.5 1 0 0 0"
         qvel="0.8 0 -2.5 0 0 4"/>
  </keyframe>
  ```

  then launch with `mujoco.MjModel.from_xml_path(...)` and set
  `data.qpos`/`data.qvel` from `model.key(...)` — or just edit
  `data.qvel` directly after `MjData` creation.

## Documentation references

- [XML reference: geom](https://mujoco.readthedocs.io/en/stable/XMLreference.html#geom)
  — `type` and `size` semantics per shape.
- [XML reference: keyframe](https://mujoco.readthedocs.io/en/stable/XMLreference.html#keyframe)
- [Contact modeling](https://mujoco.readthedocs.io/en/stable/modeling.html#contact)

## Verify

- [ ] The ball falls and rolls rather than tipping over.
- [ ] You can state the difference between `size` on a box vs a sphere.
