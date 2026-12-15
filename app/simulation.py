from math import hypot

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
)

from . import settings


class SimulationPanel(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.engine = settings.ENGINE
        self.index = 0
        self.states = []
        self.times = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.advance_simulation)
        self._create_ui()
        self.refresh()

    def _create_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)

        controls = QHBoxLayout()
        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.reset_button = QPushButton("Reset")
        self.start_button.clicked.connect(self.start_simulation)
        self.stop_button.clicked.connect(self.stop_simulation)
        self.reset_button.clicked.connect(self.reset_simulation)
        controls.addWidget(self.start_button)
        controls.addWidget(self.stop_button)
        controls.addWidget(self.reset_button)
        controls.addStretch()
        layout.addLayout(controls)

        state_box = QGroupBox("Live state")
        state_layout = QGridLayout(state_box)
        labels = (
            ("Time", "s"),
            ("X position", "m"),
            ("Y position", "m"),
            ("X velocity", "m/s"),
            ("Y velocity", "m/s"),
            ("Speed", "m/s"),
            ("X acceleration", "m/s²"),
            ("Y acceleration", "m/s²"),
            ("Acceleration", "m/s²"),
        )
        self.state_labels = {}
        for index, (name, unit) in enumerate(labels):
            cell = QFrame()
            cell_layout = QVBoxLayout(cell)
            cell_layout.setContentsMargins(5, 4, 5, 4)
            caption = QLabel(name)
            caption.setAlignment(Qt.AlignmentFlag.AlignCenter)
            value = QLabel(f"0.000 {unit}")
            value.setAlignment(Qt.AlignmentFlag.AlignCenter)
            value.setStyleSheet("font-weight: bold;")
            cell_layout.addWidget(caption)
            cell_layout.addWidget(value)
            state_layout.addWidget(cell, index // 3, index % 3)
            self.state_labels[name] = value
        layout.addWidget(state_box)

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.axes = self.figure.add_subplot(111)
        self.axes.set_xlabel("Horizontal position (m)")
        self.axes.set_ylabel("Height (m)")
        self.axes.set_title("Projectile simulation")
        self.axes.grid(True, linestyle="--", alpha=0.4)
        self.ideal_line, = self.axes.plot([], [], ":", color="gray", label="Ideal")
        self.real_line, = self.axes.plot([], [], color="royalblue", label="With air resistance")
        self.projectile, = self.axes.plot([], [], "o", color="darkorange", label="Projectile")
        self.axes.legend()
        layout.addWidget(self.canvas, stretch=1)

    def refresh(self):
        self.stop_simulation()
        self.index = 0
        engine = self.engine
        ideal_duration = engine.time
        real_duration = engine.time_real
        ideal_times = _sample_times(ideal_duration, settings.STEP)
        real_times = _sample_times(real_duration, settings.STEP)
        self.ideal_states = [
            (t, engine.x(t), engine.y(t), engine.vx(t), engine.vy(t))
            for t in ideal_times
        ]
        self.real_states = [
            (t, engine.x_real(t), engine.y_real(t), engine.vx_real(t), engine.vy_real(t))
            for t in real_times
        ]
        self.ideal_line.set_data(
            [state[1] for state in self.ideal_states],
            [state[2] for state in self.ideal_states],
        )
        self.real_line.set_data(
            [state[1] for state in self.real_states],
            [state[2] for state in self.real_states],
        )
        self.states = self.real_states if settings.REAL else self.ideal_states
        self.times = [state[0] for state in self.states]
        self._set_axes()
        self._show_state(self.states[0])
        self.canvas.draw_idle()

    def _set_axes(self):
        xs = [state[1] for state in self.ideal_states + self.real_states]
        ys = [state[2] for state in self.ideal_states + self.real_states]
        x_padding = max((max(xs) - min(xs)) * 0.08, 0.5)
        y_padding = max((max(ys) - min(ys)) * 0.12, 0.5)
        self.axes.set_xlim(min(xs) - x_padding, max(xs) + x_padding)
        self.axes.set_ylim(min(0, min(ys) - y_padding), max(ys) + y_padding)

    def _show_state(self, state):
        t, x, y, vx, vy = state
        speed = hypot(vx, vy)
        if settings.REAL:
            drag = self.engine.drag
            ax = -drag * speed * vx
            ay = -9.81 - drag * speed * vy
        else:
            ax, ay = 0.0, -9.81
        acceleration = hypot(ax, ay)
        values = {
            "Time": (t, "s"),
            "X position": (x, "m"),
            "Y position": (y, "m"),
            "X velocity": (vx, "m/s"),
            "Y velocity": (vy, "m/s"),
            "Speed": (speed, "m/s"),
            "X acceleration": (ax, "m/s²"),
            "Y acceleration": (ay, "m/s²"),
            "Acceleration": (acceleration, "m/s²"),
        }
        for name, (value, unit) in values.items():
            self.state_labels[name].setText(f"{value:.3f} {unit}")
        self.projectile.set_data([x], [y])
        self.canvas.draw_idle()

    def start_simulation(self):
        if self.timer.isActive() or len(self.states) < 2:
            return
        self.timer.setInterval(max(1, round(30 / settings.SPEED)))
        self.timer.start()
        settings.RUNNING = True

    def stop_simulation(self):
        self.timer.stop()
        settings.RUNNING = False

    def reset_simulation(self):
        self.stop_simulation()
        self.index = 0
        if self.states:
            self._show_state(self.states[0])

    def advance_simulation(self):
        self.index += 1
        if self.index >= len(self.states):
            self.index = len(self.states) - 1
            self.stop_simulation()
        self._show_state(self.states[self.index])


def _sample_times(duration, step, max_samples=2000):
    if duration <= 0:
        return [0.0]
    count = min(max_samples, max(2, int(duration / step) + 1))
    return [duration * i / (count - 1) for i in range(count)]
