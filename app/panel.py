from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QDoubleSpinBox,
    QFrame,
    QGridLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

from . import settings


class VariablePanel(QFrame):
    variables_changed = Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        title = QLabel("Configuration")
        title.setStyleSheet("font-size: 17px; font-weight: bold;")
        layout.addWidget(title)

        values = {
            "Launch height (m)": (settings.ENGINE.h, 0, 1_000_000, 0.1),
            "Launch speed (m/s)": (settings.ENGINE.v, 0, 1_000_000, 0.5),
            "Launch angle (deg)": (settings.ENGINE.ang, 0, 90, 1),
            "Mass (kg)": (settings.ENGINE.m, 0.000001, 1_000_000, 0.01),
            "Sphere radius (m)": (settings.ENGINE.r, 0, 1_000, 0.001),
            "Time step (s)": (settings.STEP, 0.001, 10, 0.01),
            "Playback speed": (settings.SPEED, 0.1, 20, 0.5),
        }
        self.inputs = {}
        form = QGridLayout()
        for row, (name, (initial, minimum, maximum, step)) in enumerate(values.items()):
            label = QLabel(name)
            control = QDoubleSpinBox()
            control.setRange(minimum, maximum)
            control.setDecimals(6)
            control.setSingleStep(step)
            control.setValue(initial)
            form.addWidget(label, row, 0)
            form.addWidget(control, row, 1)
            self.inputs[name] = control
        layout.addLayout(form)

        self.real_checkbox = QCheckBox("Include air resistance")
        self.real_checkbox.setChecked(settings.REAL)
        layout.addWidget(self.real_checkbox)

        self.apply_button = QPushButton("Apply settings")
        self.apply_button.clicked.connect(self.apply_changes)
        layout.addWidget(self.apply_button)
        layout.addStretch()

    def get_values(self):
        return {name: control.value() for name, control in self.inputs.items()}

    def apply_changes(self):
        values = self.get_values()
        engine = settings.ENGINE
        engine.h = values["Launch height (m)"]
        engine.v = values["Launch speed (m/s)"]
        engine.ang = values["Launch angle (deg)"]
        engine.m = values["Mass (kg)"]
        engine.r = values["Sphere radius (m)"]
        settings.STEP = values["Time step (s)"]
        settings.SPEED = values["Playback speed"]
        settings.REAL = self.real_checkbox.isChecked()
        self.variables_changed.emit(values)
