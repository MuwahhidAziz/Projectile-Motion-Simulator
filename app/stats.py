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
            "Trajectory errors compare ideal and drag-aware motion at the same times,",
            f"over their shared flight interval ({result['common_time']:.3f} s).",
            "",
            "POSITION AND VELOCITY",
            "Component       MAE         RMSE        Max error      Bias",
        ]
        for component, metrics in result["trajectory"].items():
            lines.append(
                f"{component.upper():<12}"
                f"{metrics['mae']:>10.4g}"
                f"{metrics['rmse']:>12.4g}"
                f"{metrics['max_absolute_error']:>14.4g}"
                f"{metrics['bias']:>11.4g}"
            )

        lines.extend(("", "FLIGHT EVENT ERRORS", "Quantity          Ideal        With drag    Absolute       Percent"))
        for name, metrics in result["events"].items():
            percent = (
                "n/a"
                if metrics["percent_error"] is None
                else f"{metrics['percent_error']:.3f}%"
            )
            lines.append(
                f"{name:<17}"
                f"{metrics['ideal']:>10.4g}"
                f"{metrics['real']:>14.4g}"
                f"{metrics['absolute_error']:>12.4g}"
                f"{percent:>12}"
            )
        self.report.setPlainText("\n".join(lines))
