import numpy as np
import matplotlib.pyplot as plt

from engine import Engine
from engine import g as G
from engine import _integrate, _AIR_DENSITY, _SPHERE_DRAG_COEFFICIENT

__all__ = [
    "time_ang", "height_ang", "range_ang", "x_t", "y_t",
    "vx_t", "vy_t", "v_t", "ax_t", "ay_t", "a_t",
]

ANGLES = np.linspace(5, 85, 33)
POINTS = 100

# Real: solid green. Ideal: dotted dark grey, drawn on top
REAL = {"color": "green", "linestyle": "-", "linewidth": 2,
        "zorder": 2, "label": "Real"}
IDEAL = {"color": "#555555", "linestyle": ":", "linewidth": 2.5,
         "zorder": 3, "label": "Ideal"}


def _modes(real):
    # None: both cases, True: real only, False: ideal only
    return [True, False] if real is None else [real]


def _at(e, ang):
    # Copy of the engine with a new angle
    c = e.copy
    c.ang = ang
    return c


def _drag(e):
    # Same drag factor the engine uses
    return (0.5 * _AIR_DENSITY * _SPHERE_DRAG_COEFFICIENT
            * np.pi * e.r**2 / e.m)


def _draw(curves, xlabel, ylabel, title):
    # curves: {True: (xs, ys), False: (xs, ys)}
    plt.figure()
    for r in (True, False):
        if r in curves:
            xs, ys = curves[r]
            plt.plot(xs, ys, **(REAL if r else IDEAL))
    both = len(curves) > 1
    if both:
        plt.legend()
    else:
        title += " (real)" if True in curves else " (ideal)"
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(True)
    plt.show()


# ---------- graphs against angle ----------

def _sweep(e, name, real):
    # Engine value for every angle
    cs = [_at(e, a) for a in ANGLES]
    if real:
        return [getattr(c, name + "_real") for c in cs]
    if name == "range":
        # Landing x, so it also works when h > 0
        return [c.x(c.time) for c in cs]
    return [getattr(c, name) for c in cs]


def _ang_graph(e, real, name, ylabel, title):
    curves = {r: (ANGLES, _sweep(e, name, r)) for r in _modes(real)}
    _draw(curves, "Angle (deg)", ylabel, title)

#time vs angle
def time_ang(e, real=None):
    _ang_graph(e, real, "time", "Time (s)", "Time of flight")

#height vs angle 
def height_ang(e, real=None):
    _ang_graph(e, real, "height", "Height (m)", "Max height")

#range vs angle
def range_ang(e, real=None):
    _ang_graph(e, real, "range", "Range (m)", "Range vs angle")


# ---------- graphs against time ----------

def _series(e, real):
    # Position, velocity and acceleration over one flight
    T = e.time_real if real else e.time
    t = np.linspace(0, T, POINTS)
    if real:
        k = _drag(e)
        rows = [_integrate(e, s)[0] for s in t]
        x, y, vx, vy = np.array(rows).T
        sp = np.hypot(vx, vy)
        ax = -k * sp * vx
        ay = -G - k * sp * vy
    else:
        th = np.radians(e.ang)
        x = np.array([e.x(s) for s in t])
        y = np.array([e.y(s) for s in t])
        vx = np.full(POINTS, e.v * np.cos(th))
        vy = e.v * np.sin(th) - G * t
        ax = np.zeros(POINTS)
        ay = np.full(POINTS, -G)
    return {"t": t, "x": x, "y": y, "vx": vx, "vy": vy, "ax": ax, "ay": ay}

def _time_graph(e, real, fn, ylabel, title):
    curves = {}
    for r in _modes(real):
        s = _series(e, r)
        curves[r] = (s["t"], fn(s))
    _draw(curves, "Time (s)", ylabel, title)

#range vs time
def x_t(e, real=None):
    _time_graph(e, real, lambda s: s["x"], "x (m)", "x vs time")

#height vs time
def y_t(e, real=None):
    _time_graph(e, real, lambda s: s["y"], "y (m)", "y vs time")


# ---------- velocity ----------

#horizontal velocity
def vx_t(e, real=None):
    _time_graph(e, real, lambda s: s["vx"],
                "Horizontal velocity (m/s)", "Horizontal velocity vs time")

#vertical velocity
def vy_t(e, real=None):
    _time_graph(e, real, lambda s: s["vy"],
                "Vertical velocity (m/s)", "Vertical velocity vs time")

#velocity magnitude
def v_t(e, real=None):
    _time_graph(e, real, lambda s: np.hypot(s["vx"], s["vy"]),
                "Speed (m/s)", "Speed vs time")


# ---------- acceleration ----------

#horizontal acceleration
def ax_t(e, real=None):
    _time_graph(e, real, lambda s: s["ax"],
                "Horizontal acceleration (m/s²)",
                "Horizontal acceleration vs time")

#vertical acceleration
def ay_t(e, real=None):
    _time_graph(e, real, lambda s: s["ay"],
                "Vertical acceleration (m/s²)",
                "Vertical acceleration vs time")

#acceleration magnitude
def a_t(e, real=None):
    _time_graph(e, real, lambda s: np.hypot(s["ax"], s["ay"]),
                "Acceleration magnitude (m/s²)",
                "Acceleration magnitude vs time")


from engine import Engine
from graphs import *

# Two launch heights, as the project requires
for h in (0, 2):
    e = Engine(m=0.1, v=30, ang=45, h=h, r=0.01)
    time_ang(e)
    height_ang(e)
    range_ang(e)
    x_t(e)
    y_t(e)
    vx_t(e)
    vy_t(e)
    v_t(e)
    ax_t(e)
    ay_t(e)
    a_t(e)
