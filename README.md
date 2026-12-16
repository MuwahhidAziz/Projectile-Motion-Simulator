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

## Run on a desktop
From a terminal in the repository root, install the Python requirements and
start the app:

```sh
python -m pip install -r requirements.txt
python main.py
```

On Ubuntu/Debian, install Qt's native display dependencies if they are missing:

```sh
sudo apt install libgl1 libegl1 libxkbcommon0 libxkbcommon-x11-0 \
  libxcb-cursor0 libxcb-icccm4 libxcb-util1 libxcb-image0 \
  libxcb-keysyms1 libxcb-render-util0 libxcb-shape0 libxcb-xkb1
```

## Run in GitHub Codespaces
Codespaces does not provide a desktop display by default. A virtual X display
and noVNC let you view the app in a browser without cloning the repository:

```sh
sudo apt update
sudo apt install -y xvfb x11vnc novnc websockify
```

Open four Codespaces terminals and run one command in each:

```sh
Xvfb :99 -screen 0 1600x1000x24 -ac
```

```sh
x11vnc -display :99 -localhost -forever -shared -nopw -rfbport 5900
```

```sh
websockify --web=/usr/share/novnc/ 6080 localhost:5900
```

```sh
DISPLAY=:99 python main.py
```

In VS Code, open the **Ports** tab, forward port `6080`, keep it **Private**,
and open it in a browser. Visit `/vnc.html?autoconnect=1&resize=scale` on the
forwarded URL. Keep the four terminals running while using the app.

The simulation view overlays the ideal and air-resistance trajectories in one
graph. Configuration and error analysis are available in tabs beside the
simulation, with live state and graph controls above the shared plot.

The error report compares position and velocity at matching times over the
shared flight interval, and reports absolute and percent differences for
flight time, maximum height, and range.