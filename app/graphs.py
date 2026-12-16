from PySide6.QtWidgets import QFrame, QGridLayout, QPushButton, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

from . import settings

_REAL_STYLE = {
    "color": "#e8752d",
    "linestyle": "-",
    "linewidth": 2,
    "zorder": 2,
}
_IDEAL_STYLE = {
    "color": "#555555",
    "linestyle": ":",
    "linewidth": 2.8,
    "zorder": 3,
}


class GraphsPanel(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.axes = self.figure.add_subplot(111)
        layout.addWidget(self.canvas, stretch=1)

        buttons = QGridLayout()
        self.buttons = {}
        for index, (name, title) in enumerate((
            ("trajectory", "Path"),
            ("height", "Height vs angle"),
            ("range", "Range vs angle"),
            ("time", "Flight time vs angle"),
            ("x_time", "X vs time"),
            ("y_time", "Y vs time"),
        )):
            button = QPushButton(title)
            button.clicked.connect(lambda _checked=False, plot=name: self.plot(plot))
            buttons.addWidget(button, index // 3, index % 3)
            self.buttons[name] = button
        layout.addLayout(buttons)
        self.current_plot = "trajectory"
        self.refresh()

    def refresh(self):
        self.plot(self.current_plot)

    def plot(self, name):
        self.current_plot = name
        self.projectile = None
        self.axes.clear()
        self.axes.grid(True, linestyle="--", alpha=0.4)
        engine = settings.ENGINE

        if name == "trajectory":
            xlabel = "Horizontal position (m)"
            ylabel = "Height (m)"
            title = "Trajectory"
            ideal_times = _times(engine.time)
            real_times = _times(engine.time_real)
            self.axes.plot(
                [engine.x_real(t) for t in real_times],
                [engine.y_real(t) for t in real_times],
                label="With air resistance",
                **_REAL_STYLE,
            )
            self.axes.plot(
                [engine.x(t) for t in ideal_times],
                [engine.y(t) for t in ideal_times],
                label="Ideal",
                **_IDEAL_STYLE,
            )
            self.projectile, = self.axes.plot(
                [],
                [],
                marker="o",
                markersize=8,
                color="darkorange",
                markeredgecolor="white",
                markeredgewidth=1,
                linestyle="None",
                label="Projectile",
                zorder=5,
            )
        elif name in ("height", "range", "time"):
            xlabel = "Launch angle (degrees)"
            angles = list(range(91))
            ideal_values = []
            real_values = []
            if name == "height":
                ylabel, title = "Maximum height (m)", "Maximum height vs launch angle"
            elif name == "range":
                ylabel, title = "Range (m)", "Range vs launch angle"
            else:
                ylabel, title = "Flight time (s)", "Flight time vs launch angle"

            for angle in angles:
                shot = engine.copy
                shot.ang = angle
                if name == "height":
                    ideal_values.append(shot.height)
                    real_values.append(shot.height_real)
                elif name == "range":
                    ideal_values.append(shot.x(shot.time))
                    real_values.append(shot.range_real)
                else:
                    ideal_values.append(shot.time)
                    real_values.append(shot.time_real)
            self.axes.plot(
                angles,
                real_values,
                label="With air resistance",
                **_REAL_STYLE,
            )
            self.axes.plot(
                angles,
                ideal_values,
                label="Ideal",
                **_IDEAL_STYLE,
            )
        else:
            if name not in ("x_time", "y_time"):
                raise ValueError(f"unknown graph: {name}")
            duration = min(engine.time, engine.time_real)
            times = _times(duration)
            xlabel = "Time (s)"
            if name == "x_time":
                ideal = [engine.x(t) for t in times]
                real = [engine.x_real(t) for t in times]
                ylabel, title = "Horizontal position (m)", "Horizontal position vs time"
            else:
                ideal = [engine.y(t) for t in times]
                real = [engine.y_real(t) for t in times]
                ylabel, title = "Height (m)", "Height vs time"
            self.axes.plot(
                times,
                real,
                label="With air resistance",
                **_REAL_STYLE,
            )
            self.axes.plot(
                times,
                ideal,
                label="Ideal",
                **_IDEAL_STYLE,
            )

        self.axes.set_xlabel(xlabel)
        self.axes.set_ylabel(ylabel)
        self.axes.set_title(title)
        self.axes.legend()
        self.figure.tight_layout()
        self.canvas.draw_idle()

    def update_projectile(self, x, y):
        if self.projectile is not None:
            self.projectile.set_data([x], [y])
            self.canvas.draw_idle()


def _times(duration, samples=101):
    if duration <= 0:
        return [0.0]
    return [duration * i / (samples - 1) for i in range(samples)]
