# Stage 3: Simulate and Observe

## Goal

Run the BalanceBot model, record its motion and sensor data, and produce
plots that make its behavior inspectable.

## Estimated Time

3 hours.

## Entry Requirements

- Stage 2 is complete.
- The BalanceBot model loads and runs in MuJoCo.
- The learner can identify the model's relevant state and sensor data.

## Activities

| Order | Activity | Type | Estimated time | Required? |
|-------|----------|------|----------------|-----------|
| 1 | Run a baseline simulation | Experiment | 45 min | Yes |
| 2 | Record robot state and sensor data | Implementation | 60 min | Yes |
| 3 | Plot and analyze the simulation results | Analysis | 75 min | Yes |

Starter references include
[the pendulum simulation](../../src/simulations/run_pendulum.py) and
[the plotting example](../../src/visualization/plot_example.py).

## Learning Resources

- [MuJoCo Python bindings](https://mujoco.readthedocs.io/en/stable/python.html)
  — load models, access simulation state, and step the simulation.
- [MuJoCo simulation programming](https://mujoco.readthedocs.io/en/stable/programming/simulation.html)
  — understand the simulation loop and `mjModel`/`mjData`.
- [MuJoCo visualization](https://mujoco.readthedocs.io/en/stable/programming/visualization.html)
  — viewer and visualization concepts.
- [Matplotlib pyplot tutorial](https://matplotlib.org/stable/tutorials/pyplot.html)
  — create and label plots from recorded data.

## Deliverables

Simulation data and labeled plots showing the robot's tilt and relevant
control or state signals.

## Completion Criteria

- The simulation runs repeatably and records the relevant data.
- The learner can produce labeled plots from a simulation run.
- The learner can explain what the plots show about the robot's
  behavior before closed-loop control.
