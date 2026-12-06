
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QFrame,
    QHBoxLayout,
    QVBoxLayout,
    QLabel
)
from PySide6.QtCore import Qt

from .panel import VariablePanel
from .graphs import GraphsPanel


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Projectile Motion Simulator")
        self.resize(1200, 750)
        self.setMinimumSize(900, 600)

        # Central widget
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # Main layout
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(16, 16, 16, 16)
        self.main_layout.setSpacing(12)

        # Upper section
        self.upper_layout = QHBoxLayout()
        self.upper_layout.setSpacing(12)

        # Three sections
        self.variable_panel = VariablePanel(self)

        self.simulation_section = self.create_section(
            "SIMULATION SECTION"
        )

        self.graphs_panel = GraphsPanel(self)

        # Set proportions
        self.upper_layout.addWidget(self.variable_panel, 3)
        self.upper_layout.addWidget(self.simulation_section, 7)
        self.upper_layout.addWidget(self.graphs_panel, 7)

        # Assemble layout
        self.main_layout.addLayout(self.upper_layout, 9)
        self.main_layout.addWidget(self.simulation_controls, 2)

        # Background styling
        self.setStyleSheet("""
            QMainWindow {
                background-color: #111D2D;
            }

            QWidget {
                color: #E5F1FF;
                font-family: Segoe UI;
                font-size: 13px;
            }

            QFrame {
                background-color: #1C2B3F;
                border: 1px solid #30435A;
                border-radius: 10px;
            }

            QLabel {
                background: transparent;
                border: none;
                font-weight: bold;
            }
        """)

    def create_section(self, title):

        section = QFrame()
        section.setFrameShape(QFrame.Shape.StyledPanel)

        layout = QVBoxLayout(section)
        layout.setContentsMargins(15, 15, 15, 15)

        label = QLabel(title)
        layout.addWidget(label)

        return section
