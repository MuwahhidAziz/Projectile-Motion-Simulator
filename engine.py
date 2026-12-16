from functools import lru_cache
from math import sin, cos, pi, radians, sqrt, hypot

g = 9.81
_AIR_DENSITY = 1.225
_SPHERE_DRAG_COEFFICIENT = 0.47
_INTEGRATION_STEP = 0.005


def _rk4_step(state, dt, drag_factor):
    # Combine four slope estimates to advance the projectile state accurately.
    def derivative(values):
        x, y, vx, vy = values
        speed = hypot(vx, vy)
        return (
            vx,
            vy,
            -drag_factor * speed * vx,
            -g - drag_factor * speed * vy,
        )

    k1 = derivative(state)
    k2 = derivative(tuple(value + dt * slope / 2 for value, slope in zip(state, k1)))
    k3 = derivative(tuple(value + dt * slope / 2 for value, slope in zip(state, k2)))
    k4 = derivative(tuple(value + dt * slope for value, slope in zip(state, k3)))
    return tuple(
        value + dt * (a + 2 * b + 2 * c + d) / 6
        for value, a, b, c, d in zip(state, k1, k2, k3, k4)
    )

@lru_cache(maxsize=32)
def _drag_factor(m, r):
    if m <= 0:
        raise ValueError("mass must be positive for air-resistance calculations")
    if r < 0:
        raise ValueError("radius cannot be negative")

    return (
        0.5 * _AIR_DENSITY * _SPHERE_DRAG_COEFFICIENT * pi * r**2 / m
    )


@lru_cache(maxsize=32)
def _integrate(m, v, ang, h, r, duration=None):
    # Cache trajectory integration by projectile parameters and optional requested time.
    drag_factor = _drag_factor(m, r)
    angle = radians(ang)
    state = (
        0.0,
        h,
        v * cos(angle),
        v * sin(angle),
    )
    elapsed = 0.0
    max_height = h
    samples = [(elapsed, state)]

    if duration is None and state[1] <= 0 and state[3] <= 0:
        return state, elapsed, max_height, tuple(samples)

    direction = 1 if duration is None or duration >= 0 else -1
    while duration is None or direction * (duration - elapsed) > 0:
        dt = direction * _INTEGRATION_STEP
        if duration is not None and abs(duration - elapsed) < abs(dt):
            dt = duration - elapsed

        next_state = _rk4_step(state, dt, drag_factor)
        next_elapsed = elapsed + dt
        max_height = max(max_height, next_state[1])

        if duration is None and next_state[1] <= 0 and next_state[3] < 0:
            fraction = state[1] / (state[1] - next_state[1])
            state = tuple(
                current + fraction * (following - current)
                for current, following in zip(state, next_state)
            )
            state = (state[0], 0.0, state[2], state[3])
            elapsed += fraction * dt
            samples.append((elapsed, state))
            return state, elapsed, max_height, tuple(samples)

        state = next_state
        elapsed = next_elapsed
        samples.append((elapsed, state))

    return state, elapsed, max_height, tuple(samples)


def _state_at(engine, duration):
    trajectory = _integrate(engine.m, engine.v, engine.ang, engine.h, engine.r)
    flight_time = trajectory[1]
    if duration < 0 or duration > flight_time:
        return _integrate(engine.m, engine.v, engine.ang, engine.h, engine.r, duration)[0]

    samples = trajectory[3]
    lower = 0
    upper = len(samples) - 1
    while lower < upper:
        middle = (lower + upper + 1) // 2
        if samples[middle][0] <= duration:
            lower = middle
        else:
            upper = middle - 1

    elapsed, state = samples[lower]
    if elapsed == duration:
        return state
    return _rk4_step(state, duration - elapsed, _drag_factor(engine.m, engine.r))

class Engine:
    __slots__ = ("m", "v", "ang", "h", "r")

    def __init__(self, m=0.7438, v=2.566, ang=45.0, h=0.0, r=0.008):
        self.m = m     # kilograms          kg   mass of projectile
        self.v = v     # meters per second  m/s  initial velocity of projectile
        self.ang = ang # degrees            deg  launch angle of projectile
        self.h = h     # meters             m    initial height of projectile at launch
        self.r = r     # meters             m    radius of projectile

    # Time of flight
    @property
    def time(self):
        return (self.v * sin(radians(self.ang)) + sqrt((self.v * sin(radians(self.ang))) ** 2 + 2 * g * self.h)) / g

    # Maximum Vertical Height
    @property
    def height(self):
        return self.h + (self.v * sin(radians(self.ang))) ** 2 / (2 * g)

    # Maximum Horizontal Displacement
    @property
    def range(self):
        return (self.v**2) * sin(radians(2 * self.ang)) / g

    # Horizontal displacement at instance t
    def x(self, t):
        return self.v * cos(radians(self.ang)) * t

    # Vertical displacement at instance t
    def y(self, t):
        return self.h + self.v * sin(radians(self.ang)) * t - 0.5 * g * t**2

    # Horizontal velocity at instance t
    def vx(self, t):
        return self.v * cos(radians(self.ang))

    # Vertical velocity at instance t
    def vy(self, t):
        return self.v * sin(radians(self.ang)) - g * t

    @property
    def time_real(self):
        return _integrate(self.m, self.v, self.ang, self.h, self.r)[1]

    @property
    def height_real(self):
        return _integrate(self.m, self.v, self.ang, self.h, self.r)[2]

    @property
    def range_real(self):
        return _integrate(self.m, self.v, self.ang, self.h, self.r)[0][0]

    def x_real(self, t):
        return _state_at(self, t)[0]

    def y_real(self, t):
        return _state_at(self, t)[1]

    def vx_real(self, t):
        return _state_at(self, t)[2]

    def vy_real(self, t):
        return _state_at(self, t)[3]

    @property
    def drag(self):
        return _drag_factor(self.m, self.r)

    @property
    def copy(self):
        return Engine(self.m, self.v, self.ang, self.h, self.r)

__all__ = ['Engine']