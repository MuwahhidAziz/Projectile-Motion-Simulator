# APLab-Project

## Overview
Repository for Applied Physics Lab Project on Projectile Motion Simulation with Interactive GUI.

## Key Features
- Interactive GUI
- Realistic & Idealistic Motion
- Customizable Initial Conditions
- Graphs & Plotting

## Graphs
- Graph for both realistic and idealistic motion
- Graph for Relation of height with angle
- Graph for Relation of range with angle
- Graph for Relation of time of flight with angle
- Graph for Relation of horizontal displacement with time
- Graph for Relation of vertical displacement with time
- Graphs for Relation of Velocity and its components with Time
- Graphs for Relation of Acceleration and its components with Time

## GUI
- Configure initial state
- Track state changes
- Configure timestep and simulation speed
- Compare ideal and air-resistance-aware motion
- View trajectory, angle-sweep, and displacement-time graphs
- Review MAE, RMSE, maximum absolute error, bias, and flight-event errors

## Run
Install the requirements and launch from the repository root:

```sh
python -m pip install -r requirements.txt
python main.py
```

On minimal Linux systems, install the Qt OpenGL runtime library as well
(`libgl1` on Debian/Ubuntu).

The error report compares position and velocity at matching times over the
shared flight interval, and reports absolute and percent differences for
flight time, maximum height, and range.