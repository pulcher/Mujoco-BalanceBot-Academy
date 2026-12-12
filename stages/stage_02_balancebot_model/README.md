# Stage 2: Build the BalanceBot Model

## Goal

Create a two-wheeled BalanceBot model in MJCF with the joints, actuators,
and sensors needed for simulation and control.

## Estimated Time

5 hours.

## Entry Requirements

- Stage 1 is complete.
- The learner can inspect and edit basic MJCF.
- MuJoCo runs on the learner's computer.

## Activities

| Order | Activity | Type | Estimated time | Required? |
|-------|----------|------|----------------|-----------|
| 1 | Define the chassis and wheel structure | Modeling | 90 min | Yes |
| 2 | Add joints and configure contact behavior | Modeling | 90 min | Yes |
| 3 | Add actuators and sensors for simulation and control | Modeling | 60 min | Yes |
| 4 | Load, run, and debug the BalanceBot model | Practice | 60 min | Yes |

The starter model is
[models/balance_bot/balance_bot.xml](../../models/balance_bot/balance_bot.xml).

## Learning Resources

- [MuJoCo modeling guide](https://mujoco.readthedocs.io/en/stable/modeling.html)
  — concepts for building MJCF models.
- [MJCF XML reference](https://mujoco.readthedocs.io/en/stable/XMLreference.html)
  — element and attribute details for bodies, joints, geoms, actuators,
  and sensors.
- [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie)
  — curated robot models to inspect for modeling patterns.

## Deliverables

A MuJoCo model of a two-wheeled BalanceBot with articulated wheels and
the actuator and sensor interfaces needed by later stages.

## Completion Criteria

- The model loads and runs in MuJoCo.
- The chassis, wheels, joints, and contact geometry are represented in
  the model.
- The model exposes the state and control interfaces needed for the
  simulation and controller stages.
