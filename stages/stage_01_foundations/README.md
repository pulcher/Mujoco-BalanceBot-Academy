# Stage 1: MuJoCo Foundations

## Goal

Run a basic MuJoCo simulation and understand enough MJCF to inspect and
modify a simple model.

## Estimated Time

3 hours.

## Entry Requirements

- Can write and run basic Python scripts using variables and functions.
- Comfortable with basic algebra.
- Has a computer that can run MuJoCo.
- No previous MuJoCo experience is required.

## Activities

| Order | Activity | Type | Estimated time | Required? |
|-------|----------|------|----------------|-----------|
| 1 | Verify the environment and run a sample simulation | Setup and practice | 45 min | Yes |
| 2 | Inspect the basic MJCF elements in a sample model | Guided study | 45 min | Yes |
| 3 | Modify a simple model | Practice | 60 min | Yes |
| 4 | Verify the model and explain its body, joint, and geom elements | Review | 30 min | Yes |

Use the [falling box](../../models/foundations/falling_box.xml),
[rolling ball](../../models/foundations/rolling_ball.xml), and
[pendulum](../../models/foundations/pendulum.xml) models as examples.

## Sub-stages

Each foundations model has a guided build walkthrough with MJCF
examples and documentation references:

| Sub-stage | Model | Focus |
|-----------|-------|-------|
| [1.1](substages/01_falling_box.md) | `falling_box.xml` | worldbody, freejoint, box geom |
| [1.2](substages/02_rolling_ball.md) | `rolling_ball.xml` | sphere geom, initial velocity |
| [1.3](substages/03_pendulum.md) | `pendulum.xml` | hinge joint, capsule geom |
| [1.4](substages/04_double_pendulum.md) | `double_pendulum.xml` | nested bodies, parent/child frames |

## Learning Resources

- [MuJoCo overview](https://mujoco.readthedocs.io/en/stable/overview.html)
  — core concepts and simulation capabilities.
- [MuJoCo Python bindings](https://mujoco.readthedocs.io/en/stable/python.html)
  — install and use the `mujoco` Python package.
- [Python tutorial](https://docs.python.org/3/tutorial/)
  — refresh variables, functions, and basic Python.
- [Repository installation verification guide](../../docs/getting_started/installation_verification.md)
  — verify the local MuJoCo environment.

## Deliverables

A working MuJoCo setup and a modified simple model that runs in the
viewer.

## Completion Criteria

- The learner can launch and run a sample simulation.
- The modified model loads and runs without errors.
- The learner can explain the purpose of its bodies, joints, and geoms.
