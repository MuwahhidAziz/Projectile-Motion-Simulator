from PySide6.QtWidgets import QFrame, QLabel, QPlainTextEdit, QVBoxLayout

from analysis import motion_error
from . import settings


class StatsPanel(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)

        title = QLabel("Motion error analysis")
        title.setStyleSheet("font-size: 17px; font-weight: bold;")
        layout.addWidget(title)

        self.report = QPlainTextEdit()
        self.report.setReadOnly(True)
        self.report.setObjectName("errorReport")
        layout.addWidget(self.report, stretch=1)
        self.refresh()

    def refresh(self):
        result = motion_error(settings.ENGINE)
        lines = [
            f"Compared at matching times over {result['common_time']:.3f} s.",
            "",
            "POSITION AND VELOCITY",
        ]
        component_names = {
            "x": "Horizontal position (m)",
            "y": "Vertical position (m)",
            "vx": "Horizontal velocity (m/s)",
            "vy": "Vertical velocity (m/s)",
        }
        for component, metrics in result["trajectory"].items():
            lines.append(component_names[component])
            lines.append(
                f"  MAE {metrics['mae']:.4g} | RMSE {metrics['rmse']:.4g}"
            )
            lines.append(
                f"  Max {metrics['max_absolute_error']:.4g} | "
                f"Bias {metrics['bias']:.4g}"
            )

        lines.extend(("", "FLIGHT EVENT ERRORS"))
        event_names = {
            "flight_time": ("Flight time", "s"),
            "maximum_height": ("Maximum height", "m"),
            "range": ("Range", "m"),
        }
        for name, metrics in result["events"].items():
            label, unit = event_names[name]
            percent = (
                "n/a"
                if metrics["percent_error"] is None
                else f"{metrics['percent_error']:.3f}%"
            )
            lines.append(
                f"{label}: ideal {metrics['ideal']:.4g} | "
                f"air {metrics['real']:.4g}"
            )
            lines.append(
                f"  Absolute error {metrics['absolute_error']:.4g} {unit} "
                f"({percent})"
            )
        self.report.setPlainText("\n".join(lines))
