# Sub-stage 2.4: Sensors

Expose the measurements a balance controller needs: chassis tilt,
angular rate, and wheel velocities. This fills in `sensors.xml`.

Estimated time: 60 minutes.

## What you will create

`models/balance_bot/sensors.xml` — a `<sensor>` section, plus the
`<include>` line in `balance_bot.xml`.

## What the controller needs

A balancing controller typically reads:

- **Tilt** — which way the chassis leans (the error to correct).
- **Tilt rate** — how fast it's falling (for damping).
- **Wheel velocities** — to avoid commanding wheel spin that fights
  the balance correction.

## Walkthrough

Replace `sensors.xml` contents with:

```xml
<mujoco>
  <sensor>
    <framequat name="chassis_quat" objtype="body"
               objname="chassis"/>
    <gyro name="chassis_gyro" site="imu_site"/>
    <jointpos name="left_wheel_pos" joint="left_wheel"/>
    <jointpos name="right_wheel_pos" joint="right_wheel"/>
    <jointvel name="left_wheel_vel" joint="left_wheel"/>
    <jointvel name="right_wheel_vel" joint="right_wheel"/>
  </sensor>
</mujoco>
```

And in `balance_bot.xml`, after the actuators include:

```xml
  <include file="sensors.xml"/>
```

### Sensor-by-sensor

- `framequat` returns the chassis body's orientation as a quaternion
  in `data.sensordata`. From it you compute tilt (pitch angle) in
  Python — see `src/simulations/balance_bot_env.py` for the math.
- `gyro` needs a **site**: add one to the chassis in
  `balance_bot.xml` inside the chassis body:

  ```xml
  <site name="imu_site" pos="0 0 0" size="0.005" rgba="1 0 0 1"/>
  ```

  It reports angular velocity in the site frame — your tilt rate.
- `jointpos`/`jointvel` read the wheel hinge angle and speed directly.
  These are the simplest sensors in MJCF and the easiest to verify.

### Verify

```powershell
python -c "import mujoco; \
m = mujoco.MjModel.from_xml_path('models/balance_bot/balance_bot.xml'); \
print('sensors:', m.nsensor); \
print([mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_SENSOR, i) for i in range(m.nsensor)]); \
d = mujoco.MjData(m); mujoco.mj_forward(m, d); \
print('sensordata:', d.sensordata)"
```

`sensordata` is a flat vector; each sensor's width is in
`model.sensor_dim`. `framequat` occupies 4 values, `gyro` 3, each
`jointpos`/`jointvel` 1.

## Run from a file (optional)

Prefer a file over the inline command? The same verification is in
[`examples/04_sensors.py`](../examples/04_sensors.py). From the repo
root:

```powershell
python stages/stage_02_balancebot_model/examples/04_sensors.py
```

## What it should look like

- At rest upright: `framequat` ≈ `[1, 0, 0, 0]` (identity), gyro ≈ 0,
  wheel sensors ≈ 0.
- Tip the chassis (set `d.qpos` for the freejoint) and re-run
  `mj_forward` — the quaternion and gyro values change.

## Try it

- Add `<accelerometer name="accel" site="imu_site"/>` — it measures
  proper acceleration (specific force), which reads ~+9.81 on Z at
  rest. Useful for comparing against the gyro in later analysis.
- Print `model.sensor_dim` and `model.sensor_adr` to map
  `sensordata` offsets — you'll need this when logging in Stage 3.

## Documentation references

- [XML reference: sensor](https://mujoco.readthedocs.io/en/stable/XMLreference.html#sensor)
  — all sensor types and their `objtype`/`objname`/`site` fields.
- [Python: sensordata layout](https://mujoco.readthedocs.io/en/stable/python.html)
- [Computation: sensors](https://mujoco.readthedocs.io/en/stable/computation/sensor.html)

## Verify

- [ ] `m.nsensor` matches the sensors you defined.
- [ ] `sensordata` returns plausible values at rest.
- [ ] Sensor names and the quaternion→tilt math are recorded in
  NOTES.md (the controller stage depends on them).
