from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QTabWidget, QVBoxLayout, QWidget

from .graphs import GraphsPanel
from .panel import VariablePanel
from .simulation import SimulationPanel
from .stats import StatsPanel


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Projectile Motion Simulator")
        self.resize(1600, 1000)
        self.setMinimumSize(1280, 800)

        central = QWidget(self)
        self.setCentralWidget(central)
        layout = QHBoxLayout(central)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        self.variable_panel = VariablePanel(self)
        self.simulation_panel = SimulationPanel(self)
        self.graphs_panel = GraphsPanel(self)
        self.stats_panel = StatsPanel(self)

        self.sidebar_tabs = QTabWidget(self)
        self.sidebar_tabs.addTab(self.variable_panel, "Configuration")
        self.sidebar_tabs.addTab(self.stats_panel, "Analysis")
        layout.addWidget(self.sidebar_tabs, 3)

        workspace = QWidget(self)
        workspace_layout = QVBoxLayout(workspace)
        workspace_layout.setContentsMargins(0, 0, 0, 0)
        workspace_layout.setSpacing(8)
        workspace_layout.addWidget(self.simulation_panel)
        workspace_layout.addWidget(self.graphs_panel, stretch=1)
        layout.addWidget(workspace, 7)

        self.variable_panel.variables_changed.connect(self.refresh_panels)
        self.simulation_panel.trajectory_position_changed.connect(
            self.graphs_panel.update_projectile
        )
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
            QTabWidget::pane {
                border: 1px solid #30435A;
                border-radius: 8px;
            }
            QTabBar::tab {
                background-color: #1C2B3F;
                border: 1px solid #30435A;
                padding: 8px 14px;
            }
            QTabBar::tab:selected {
                background-color: #294765;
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
        self.graphs_panel.refresh()
        self.stats_panel.refresh()
        self.simulation_panel.refresh()
