# Sub-stage 2.3: Actuators

Add motors that spin the wheels. This is where `actuators.xml` comes
in — the file exists so actuator definitions can be edited (or
swapped, e.g. position vs velocity actuators) without touching the
model body.

Estimated time: 60 minutes.

## What you will create

`models/balance_bot/actuators.xml` — an `<actuator>` section with one
motor per wheel, plus the `<include>` line in `balance_bot.xml`.

## Walkthrough

### 1. How actuator files fit together

MJCF `<include file="..."/>` inserts the included file's top-level
sections at that point. The starter `actuators.xml` already contains
an empty `<mujoco>` document; replace its contents with:

```xml
<mujoco>
  <actuator>
    <motor name="left_wheel_motor" joint="left_wheel"
           gear="20" ctrlrange="-10 10"/>
    <motor name="right_wheel_motor" joint="right_wheel"
           gear="20" ctrlrange="-10 10"/>
  </actuator>
</mujoco>
```

And in `balance_bot.xml`, inside the root `<mujoco>` element (after
`</worldbody>`):

```xml
  <include file="actuators.xml"/>
```

The include path is relative to `balance_bot.xml`.

### 2. What each attribute does

- `joint="left_wheel"` — which joint this motor drives.
- `gear="20"` — transmission ratio. The motor's generalized force is
  `gear * ctrl`. Think of it as "motor torque per unit command";
  higher gear = stronger but the same `ctrl` spins the wheel faster.
  Start at 10–30 and tune later.
- `ctrlrange="-10 10"` — clamps `data.ctrl` inputs to ±10. Without
  it, controllers can command absurd torques.
- `forcerange` (optional) — clamps the actual force applied, useful
  for modeling torque-limited motors. Add e.g.
  `forcerange="-5 5"` once you know roughly what torque you need.

### 3. Verify

```powershell
python -c "import mujoco; \
m = mujoco.MjModel.from_xml_path('models/balance_bot/balance_bot.xml'); \
print('actuators:', m.nu); \
print([mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_ACTUATOR, i) for i in range(m.nu)])"
```

Expected: `actuators: 2` with `left_wheel_motor` and
`right_wheel_motor`. `data.ctrl` now has 2 entries — index 0 drives
the left wheel, index 1 the right.

## Run from a file (optional)

Prefer a file over copying the snippets? The same verify-and-drive
example is in
[`examples/03_actuators.py`](../examples/03_actuators.py). From the
repo root:

```powershell
python stages/stage_02_balancebot_model/examples/03_actuators.py
```

## What it should look like

Still nothing visible — motors only matter when something writes to
`data.ctrl`. Quick open-loop test:

```python
import mujoco, mujoco.viewer
m = mujoco.MjModel.from_xml_path("models/balance_bot/balance_bot.xml")
d = mujoco.MjData(m)
with mujoco.viewer.launch_passive(m, d) as v:
    while v.is_running():
        d.ctrl[:] = [5.0, 5.0]   # both wheels same command
        mujoco.mj_step(m, d)
        v.sync()
```

The bot should drive forward (or pirouette, depending on geometry) —
wheels spin and the chassis moves. It will fall over quickly; that is
fine, this is open-loop.

## Try it

- `d.ctrl[:] = [5.0, -5.0]` — wheels counter-rotate: the bot spins in
  place.
- Remove `ctrlrange` and command `ctrl = 1000` — watch instability.

## Documentation references

- [XML reference: actuator](https://mujoco.readthedocs.io/en/stable/XMLreference.html#actuator)
  — `motor`, `gear`, `ctrlrange`, `forcerange`.
- [XML reference: include](https://mujoco.readthedocs.io/en/stable/XMLreference.html#include)
- [Actuator types overview](https://mujoco.readthedocs.io/en/stable/modeling.html#actuators)

## Verify

- [ ] `m.nu == 2` and both motors appear by name.
- [ ] `d.ctrl` has length 2 and `ctrlrange` clamps inputs.
- [ ] An open-loop command visibly spins the wheels.
- [ ] Actuator choices (gear, ranges) are recorded in NOTES.md.
