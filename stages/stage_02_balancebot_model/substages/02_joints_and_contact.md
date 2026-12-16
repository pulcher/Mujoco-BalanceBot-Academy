# Sub-stage 2.2: Joints and Contact Behavior

Add the hinge joints that let the wheels spin, and tune contact
parameters so the wheels grip the floor instead of sliding like ice.

Estimated time: 90 minutes.

## What you will create

- `<joint>` elements inside each wheel body in
  `models/balance_bot/balance_bot.xml`.
- Contact parameters (`friction`, `condim`, `solref`, `solimp`) on the
  geoms.

## Walkthrough

### 1. Wheel hinge joints

Inside each wheel `<body>`, **before** the geom (order does not
matter, but joint-first reads naturally):

```xml
      <body name="left_wheel" pos="0 0.08 -0.08">
        <joint name="left_wheel" type="hinge" axis="0 1 0"
               damping="0.01"/>
        <geom .../>
      </body>
```

- `type="hinge" axis="0 1 0"` — rotation about the local Y axis,
  which is the wheel axle direction established in 2.1.
- `damping="0.01"` adds a small viscous friction so an unforced wheel
  doesn't spin forever. Real motors have friction; keep it small.
- Naming the joint the same as its body (`left_wheel`) is a common
  convention and makes `data.ctrl`/sensor lookups obvious.

### 2. Contact behavior

Wheel-floor contact is what converts wheel rotation into forward
motion. Two knobs matter:

```xml
      <geom name="left_wheel_geom" type="cylinder" ...
            friction="1.0 0.005 0.0001" condim="3"/>
```

- `friction="slide spin roll"` — three coefficients. `1.0` is the
  tangential (sliding) friction: higher = grippier floor. The spin
  and roll values are tiny torsional/rolling friction.
- `condim="3"` gives the contact 3 constraint dimensions (no spin
  constraint), appropriate for wheels. The floor keeps its default.
- Optional: `solref="0.02 1"` and `solimp="0.9 0.95 0.001"` control
  contact stiffness/damping — only touch these if the sim jitters.

Give the chassis geom `condim="1"` (or leave default) — if the
chassis ever touches the floor the robot has already fallen.

### 3. Verify the joints exist

```powershell
python -c "import mujoco; \
m = mujoco.MjModel.from_xml_path('models/balance_bot/balance_bot.xml'); \
print('joints:', m.njnt, 'dof:', m.nv); \
print([mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, i) for i in range(m.njnt)])"
```

Expected: 7 joints total — 6 from the chassis `freejoint` + 2 wheel
hinges = actually `njnt` counts joints, so 1 freejoint + 2 hinges =
3 joints, `nv` = 6 + 2 = 8 DOF.

## Run from a file (optional)

Prefer a file over the inline command? The same verification is in
[`examples/02_joints_and_contact.py`](../examples/02_joints_and_contact.py).
From the repo root:

```powershell
python stages/stage_02_balancebot_model/examples/02_joints_and_contact.py
```

## What it should look like

- In the viewer, the wheels still can't spin on their own — there
  are no actuators yet. But you can verify the joints exist:
  `python -c "...; d.qvel[6] = 5; mujoco.mj_step(m,d) ..."` spins the
  left wheel in place.
- The robot still topples if you push it — nothing drives the wheels
  yet, and there's no controller. That's expected.

## Try it

- Set `friction="0.1 ..."` on the wheels and flick a wheel — it
  should slide rather than grip.
- Add `armature="0.001"` to a wheel joint to simulate rotor inertia.

## Documentation references

- [XML reference: joint](https://mujoco.readthedocs.io/en/stable/XMLreference.html#joint)
  — `damping`, `frictionloss`, `armature`.
- [XML reference: geom](https://mujoco.readthedocs.io/en/stable/XMLreference.html#geom)
  — `friction`, `condim`, `solref`, `solimp`.
- [Computation: contact](https://mujoco.readthedocs.io/en/stable/computation/contact.html)

## Verify

- [ ] `njnt` = 3 and `nv` = 8 for your model.
- [ ] Wheel joints are named `left_wheel` and `right_wheel`.
- [ ] Contact friction is set on the wheel geoms.
- [ ] Joint choices are recorded in NOTES.md.
