# Digital Twin Concept

A digital twin is a simulated model kept synchronized with a physical
system closely enough that experiments in the sim predict real
behavior. This course builds the *simulation half* of that idea.

## What this repo provides

- A parameterized MJCF model of the BalanceBot (dimensions, masses,
  friction, actuator limits all explicit and editable).
- A simulation loop (`BalanceBotEnv`) that mirrors how a real
  controller would interact: observe → compute → actuate → step.
- Logging and plotting so sim behavior is inspectable and comparable
  to sensor logs from hardware later.

## The gap this course does NOT close

A useful digital twin needs **model fidelity**: motor torque curves,
friction, sensor noise, latency, and mass distribution matching the
real robot. This course uses idealized actuators (`motor` with fixed
`gear`) and perfect sensors — fine for learning control, insufficient
for deployment. Closing that gap is the subject of the separate
sim-to-real academy.

## Practices that transfer

Even without hardware, the habits here carry over:

- Record modeling assumptions (NOTES.md) — they become the fidelity
  checklist later.
- Log at a fixed rate with timestamps — same format as real logs.
- Define pass/fail criteria before testing — same discipline as
  hardware validation.

## Reference

- [Digital twins (IBM explainer)](https://www.ibm.com/think/topics/digital-twin)
- Grieves' original formulation via NAFEMS — search "digital twin
  Grieves information mirror".
