from PySide6.QtWidgets import (
    QFrame, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout
)
from PySide6.QtCore import Signal
from ..graphs import *
from . import settings


class GraphsPanel(QFrame):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setFrameShape(QFrame.Shape.StyledPanel)

        self.main_layout = QVBoxLayout(self)

        title = QLabel("Graphs")
        self.main_layout.addWidget(title)

        # Graph buttons
        self.buttons = {}

        self.add_graph_button("Max Height vs Angle", self.plot_height_angle)
        self.add_graph_button("Max Range vs Angle", self.plot_range_time)
        self.add_graph_button("Time of Flight vs Angle", self.plot_time_angle)
        self.add_graph_button("Height vs Time", self.plot_height_time)
        self.add_graph_button("Range vs Time", self.plot_range_time)

    def add_graph_button(self, name, function):

        button = QPushButton(name)
        button.clicked.connect(function)

        self.main_layout.addWidget(button)

        self.buttons[name] = button

    # Graph functions

    def plot_height_angle(self):
        print("Plotting Maximum Height vs Angle")
        height_ang(settings.ENGINE, settings.REAL)

    def plot_range_angle(self):
        print("Plotting Maximum Range vs Angle")
        range_ang(settings.ENGINE, settings.REAL)

    def plot_time_angle(self):
        print("Plotting Time of Flight vs Angle")
        time_ang(settings.ENGINE, settings.REAL)

    def plot_range_time(self):
        print("Plotting Horizontal Displacement vs Time")
        x_t(settings.ENGINE, settings.REAL)

    def plot_height_time(self):
        print("Plotting Vertical Displacement vs Time")
        y_t(settings.ENGINE, settings.REAL)