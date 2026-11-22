from math import sin, cos, radians, sqrt

g = 9.81

class Engine:
    __slots__ = ("m1", "m2", "v1", "ang", "h")

    def __init__(self, m1=0.1, m2=0.1, v1=3, ang=45, h=0):
        self.m1 = m1
        self.m2 = m2
        self.v1 = v1
        self.ang = ang
        self.h = h

    @property
    def time(self):
        return (self.v1 * sin(radians(self.ang)) + sqrt((self.v1 * sin(radians(self.ang))) ** 2 + 2 * g * self.h)) / g

    @property
    def height(self):
        return self.h + (self.v1 * sin(radians(self.ang))) ** 2 / (2 * g)

    @property
    def range(self):
        return (self.v1**2) * sin(radians(2 * self.ang)) / g

    @property
    def v2(self):
        return self.m1 * self.v1 / self.m2

    def x(self, t):
        return self.v1 * cos(radians(self.ang)) * t

    def y(self, t):
        return self.h + self.v1 * sin(radians(self.ang)) * t - 0.5 * g * t**2

    @property
    def copy(self):
        return Engine(self.m1, self.m2, self.v1, self.ang, self.h)

SIM = Engine()

__all__ = ['Engine', 'SIM']