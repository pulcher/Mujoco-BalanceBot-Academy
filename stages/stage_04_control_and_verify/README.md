# Stage 4: Control and Verify

## Goal

Integrate and tune a PID controller in the MuJoCo simulation and
demonstrate that the BalanceBot can balance and recover from a small
initial tilt or disturbance.

## Estimated Time

5 hours.

## Entry Requirements

- Stage 3 is complete.
- The learner can run the simulation and inspect plotted tilt and
  control output.
- The model exposes the state and actuator interfaces needed by the
  controller.

## Activities

| Order | Activity | Type | Estimated time | Required? |
|-------|----------|------|----------------|-----------|
| 1 | Connect the PID controller to the simulation | Implementation | 90 min | Yes |
| 2 | Tune controller gains | Experiment | 90 min | Yes |
| 3 | Test recovery from an initial tilt or disturbance | Verification | 60 min | Yes |
| 4 | Capture plots and explain the results | Assessment | 60 min | Yes |

Starter references include
[the PID controller](../../src/controllers/pid.py) and
[its current test](../../tests/test_pid.py).

## Sub-stages

| Sub-stage | Activity | What you produce |
|-----------|----------|------------------|
| [4.1](substages/01_connect_controller.md) | Connect the PID controller | controlled sim script |
| [4.2](substages/02_tune_gains.md) | Tune controller gains | gain sweep + results table |
| [4.3](substages/03_disturbance_test.md) | Recovery from disturbance | pass/fail test + recovery plot |
| [4.4](substages/04_results_and_report.md) | Capture plots and explain | final figures + write-up |

## Learning Resources

- [MuJoCo simulation programming](https://mujoco.readthedocs.io/en/stable/programming/simulation.html)
  — where control inputs are applied during a simulation step.
- [PID control and derivative on measurement](https://controlguru.com/pid-control-and-derivative-on-measurement/)
  — PID terms, tuning parameters, and a practical derivative formulation.
- [Python Control Systems Library tutorial](https://python-control.readthedocs.io/en/latest/examples/python-control_tutorial.html)
  — supplementary feedback-system and response-analysis examples.

## Deliverables

A simulated BalanceBot with a PID controller, repeatable test results,
and labeled plots of tilt and control output.

## Completion Criteria

- The controller is connected to the MuJoCo simulation and its gains
  can be adjusted.
- The simulated robot balances upright and recovers from a small
  initial tilt or disturbance.
- The learner submits labeled plots of tilt and control output and
  explains the tuning and observed response.
- Numeric tolerance and recovery-time thresholds are documented after
  the model and simulation parameters are established.
