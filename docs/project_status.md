# Project Status

## Project Vision

Build a self-study academy that takes learners from basic Python and
algebra to a PID-controlled, two-wheeled BalanceBot simulation in
MuJoCo.

The final deliverable is a simulation that balances upright, recovers
from a small initial tilt or disturbance, and produces plots of tilt
and control output. Physical hardware and sim-to-real transfer belong
in a separate academy.

## Current Course

- Planned duration: four weeks, about 16 learner-hours.
- Planned stages: four.
- Course brief and stage guides: defined.
- Substantive lesson content and BalanceBot integration: still to be
  developed.

## Stage Progress

### Stage 1: MuJoCo Foundations

- [x] Define entry requirements, activities, deliverables, and
  completion criteria.
- [ ] Verify the learner setup and develop the foundations lessons.
- [ ] Validate the simple-model exercises.

### Stage 2: Build the BalanceBot Model

- [x] Define model goals and stage activities.
- [ ] Implement chassis and wheel geometry, joints, and contacts.
- [ ] Add and verify actuator and sensor interfaces.
- [ ] Demonstrate the model in the MuJoCo viewer.

### Stage 3: Simulate and Observe

- [x] Define logging and plotting outcomes.
- [ ] Implement a repeatable simulation loop.
- [ ] Record and plot robot state, tilt, and control output.

### Stage 4: Control and Verify

- [x] Define the PID-control capstone.
- [ ] Connect the controller to the MuJoCo simulation.
- [ ] Tune and evaluate balance and disturbance recovery.
- [ ] Define numeric recovery tolerance and duration after model
  parameters are established.

## Scope Boundary

This repository covers simulation and classical PID control. It does
not cover robot construction, electronics, motor drivers, or deployment
to physical hardware. Reinforcement learning is not part of the current
four-week course plan.

## Current Priority

Implement and validate the two-wheeled BalanceBot MJCF model in
`models/balance_bot/`, then connect it to the simulation and controller
pipeline.

Success means the model loads in MuJoCo, exposes the state and actuator
interfaces needed by the later stages, and has focused tests for its
structure and behavior.

## Known Decisions

- Learners know basic Python and algebra but are new to MuJoCo,
  robotics, and control systems.
- This course uses four stages and targets about 16 learner-hours over
  four weeks.
- Sim-to-real transfer is planned for a separate academy.
- Numeric balance/recovery thresholds remain open until the model is
  implemented and evaluated.
