# MuJoCo BalanceBot Simulation Course

## Course Brief

### Mode

Update existing course

### Audience

Learners who can write and run basic Python scripts, use variables and
functions, and work with basic algebra. No MuJoCo, robotics, or
control-systems experience is assumed.

### Starting Expectation

Learners have a computer that can run MuJoCo and basic Python
programming experience. They do not need robotics or control theory
background.

### End-Result Goal

Build and run a simulated two-wheeled balance bot in MuJoCo. The
simulation should balance upright, recover from a small initial tilt or
disturbance, and produce plots of the robot's tilt and control output.
This academy covers simulation only; sim-to-real work belongs in a
separate academy.

### Target Total Time

About 16 learner-hours over four weeks, approximately four hours per
week.

### Planned Number of Stages

4

### Constraints and Assumptions

- The course uses MuJoCo simulation and does not require physical robot
  hardware.
- Stage times are planning estimates; setup and simulation performance
  may vary by computer.
- The numeric tolerance and duration for successful disturbance
  recovery will be set after the robot model and simulation parameters
  are established.

### Existing Course Materials

The repository contains starter MuJoCo models, a pendulum simulation,
an initial PID controller, and basic plotting/test examples. These
materials need to be expanded and connected to the BalanceBot project.

## Learning Outcomes

By the end of the course, learners can:

- Run and inspect a basic MuJoCo simulation.
- Read and modify MJCF bodies, joints, geoms, actuators, and sensors.
- Build a two-wheeled BalanceBot model in MuJoCo.
- Run the model and record and plot its tilt and control output.
- Integrate and tune a PID controller for the simulated robot.
- Demonstrate balance and recovery from a small initial tilt or
  disturbance, and explain the simulation results.

## Course Path

| Order | Stage | Stage goal | Estimated time | Evidence of completion |
|-------|-------|------------|----------------|------------------------|
| 1 | [MuJoCo foundations](../../stages/stage_01_foundations/README.md) | Run a simulation and understand basic MJCF. | 3 hours | A simple model runs and the learner can explain its basic model elements. |
| 2 | [Build the BalanceBot model](../../stages/stage_02_balancebot_model/README.md) | Create the two-wheeled robot model and its sensor/actuator interfaces. | 5 hours | The BalanceBot MJCF model loads and runs in MuJoCo. |
| 3 | [Simulate and observe](../../stages/stage_03_simulate_and_observe/README.md) | Record and visualize the robot's simulated behavior. | 3 hours | Simulation data and labeled plots show tilt and control output. |
| 4 | [Control and verify](../../stages/stage_04_control_and_verify/README.md) | Integrate a controller and demonstrate balance and recovery. | 5 hours | The simulated robot balances, recovers from a small disturbance, and produces results for review. |

## Final Assessment

Demonstrate the two-wheeled BalanceBot running in MuJoCo with a
PID-controlled balance behavior. Show that it can balance upright and
recover from a small initial tilt or disturbance, and submit labeled
plots of tilt and control output with a short explanation of controller
tuning and results. The numeric recovery threshold will be specified
once the model and simulation parameters are established.
