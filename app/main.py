from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QWidget

from .graphs import GraphsPanel
from .panel import VariablePanel
from .simulation import SimulationPanel
from .stats import StatsPanel


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Projectile Motion Simulator")
        self.resize(1500, 900)
        self.setMinimumSize(1150, 700)

        central = QWidget(self)
        self.setCentralWidget(central)
        layout = QHBoxLayout(central)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(12)

        self.variable_panel = VariablePanel(self)
        self.simulation_panel = SimulationPanel(self)
        self.graphs_panel = GraphsPanel(self)
        self.stats_panel = StatsPanel(self)

        layout.addWidget(self.variable_panel, 2)
        layout.addWidget(self.simulation_panel, 5)
        layout.addWidget(self.graphs_panel, 3)
        layout.addWidget(self.stats_panel, 3)

        self.variable_panel.variables_changed.connect(self.refresh_panels)
        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #111D2D;
                color: #E5F1FF;
                font-family: Segoe UI;
                font-size: 13px;
            }
            QFrame, QGroupBox {
                background-color: #1C2B3F;
                border: 1px solid #30435A;
                border-radius: 8px;
            }
            QLabel {
                background: transparent;
                border: none;
            }
            QPushButton {
                background-color: #294765;
                border: 1px solid #486887;
                border-radius: 5px;
                padding: 6px;
            }
            QPushButton:hover {
                background-color: #365B7E;
            }
            QDoubleSpinBox, QCheckBox {
                background-color: #17263A;
                border: 1px solid #486078;
                border-radius: 4px;
                padding: 4px;
            }
        """)
        self.refresh_panels()

    def refresh_panels(self, _values=None):
        self.simulation_panel.refresh()
        self.stats_panel.refresh()
        self.graphs_panel.refresh()
