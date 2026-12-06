from PySide6.QtWidgets import (
    QFrame, QLabel, QDoubleSpinBox,
    QVBoxLayout, QHBoxLayout, QPushButton
)
from PySide6.QtCore import Signal
from . import settings

class VariablePanel(QFrame):

    variables_changed = Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setFrameShape(QFrame.Shape.StyledPanel)

        self.inputs = {}

        # Variable constraints
        self.constraints = {
            "Height":   {"min": 0.0,      "max": 1e100},
            "Velocity": {"min": 0.0,      "max": 1e100},
            "Angle":    {"min": 0.0,      "max": 90.0},
            "Mass":     {"min": 0.000001, "max": 1e100},
            "Radius":   {"min": 0.000001, "max": 1e100},
            "Step":     {"min": 0.000001, "max": 1e100},
            "Speed":    {"min": 0.000001, "max": 1e100}
        }
        e = settings.ENGINE
        self.defaults = {
            "Height": e.h,
            "Velocity": e.v,
            "Angle": e.ang,
            "Mass": e.m,
            "Radius": e.r,
            "Step": settings.STEP,
            "Speed": settings.SPEED
        }

        self.main_layout = QVBoxLayout(self)

        title = QLabel("Variable Configuration")
        self.main_layout.addWidget(title)

        for name, limits in self.constraints.items():
            self.add_variable(name, limits)

        self.apply_button = QPushButton("Apply")
        self.apply_button.clicked.connect(self.apply_changes)

        self.main_layout.addWidget(self.apply_button)

    def add_variable(self, name, limits):

        row = QHBoxLayout()

        label = QLabel(name)

        spinbox = QDoubleSpinBox()
        spinbox.setRange(limits["min"], limits["max"])
        spinbox.setDecimals(6)
        spinbox.setSingleStep(0.1)
        spinbox.setValue(self.defaults[name])

        row.addWidget(label)
        row.addWidget(spinbox)

        self.main_layout.addLayout(row)

        self.inputs[name] = spinbox

    def get_values(self):
        return {
            name: widget.value()
            for name, widget in self.inputs.items()
        }

    def apply_changes(self):
        values = self.get_values()

        settings.STEP = values["Step"]
        settings.SPEED = values["Speed"]

        settings.ENGINE.h = values["Height"]
        settings.ENGINE.v = values["Velocity"]
        settings.ENGINE.ang = values["Angle"]
        settings.ENGINE.m = values["Mass"]
        settings.ENGINE.r = values["Radius"]

        self.variables_changed.emit(values)