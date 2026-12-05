import numpy as np
import matplotlib.pyplot as plt

__all__ = ["time_ang", "height_ang", "range_ang", "x_t", "y_t"]

ANGLES = np.linspace(5, 85, 33)
POINTS = 100

def _at(e, ang):
    # Copy of the engine with a new angle
    c = e.copy
    c.ang = ang
    return c

def _sweep(e, name, real):
    # Engine property for every angle
    attr = name + "_real" if real else name
    return [getattr(_at(e, a), attr) for a in ANGLES]

def _plot(xs, ys, xlabel, ylabel, title, real):
    plt.figure()
    plt.plot(xs, ys)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title + (" (real)" if real else " (ideal)"))
    plt.grid(True)
    plt.show()

#ploting time vs ang 
def time_ang(e, real=False):
    T = _sweep(e, "time", real)
    _plot(ANGLES, T, "Angle (deg)", "Time (s)", "Time of flight", real)

#ploting height vs angle 
def height_ang(e, real=False):
    H = _sweep(e, "height", real)
    _plot(ANGLES, H, "Angle (deg)", "Height (m)", "Max height", real)

#ploting range vs angle 
def range_ang(e, real=False):
    if real:
        R = _sweep(e, "range", True)
    else:
        # x at landing time, so it also works when h > 0
        R = [c.x(c.time) for c in (_at(e, a) for a in ANGLES)]
    _plot(ANGLES, R, "Angle (deg)", "Range (m)", "Range vs angle", real)

#ploting horizontal displacement vs time 
def x_t(e, real=False):
    f = e.x_real if real else e.x
    T = e.time_real if real else e.time
    t = np.linspace(0, T, POINTS)
    _plot(t, [f(s) for s in t], "Time (s)", "x (m)", "x vs time", real)

#ploting vertical displacement vs time 
def y_t(e, real=False):
    f = e.y_real if real else e.y
    T = e.time_real if real else e.time
    t = np.linspace(0, T, POINTS)
    _plot(t, [f(s) for s in t], "Time (s)", "y (m)", "y vs time", real)

from engine import Engine
from graphs import *

for h in (0, 2):
    e = Engine(m=0.1, v=30, ang=45, h=h, r=0.01)
    range_ang(e)
    range_ang(e, real=True)
    height_ang(e)
    height_ang(e, real=True)
    time_ang(e)
    time_ang(e, real=True)
    x_t(e)
    x_t(e, real=True)
    y_t(e)
    y_t(e, real=True)
