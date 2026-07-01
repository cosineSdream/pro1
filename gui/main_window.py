from PySide6.QtWidgets import QMainWindow, QTabWidget
from .knowledge_browser import KnowledgeBrowser
from .simulator_panel import SimulatorPanel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculus Simulator")
        self.resize(1000, 700)

        # 加载 QSS
        with open('assets/style.qss', 'r') as f:
            self.setStyleSheet(f.read())

        self.tabs = QTabWidget()
        self.tabs.addTab(KnowledgeBrowser(), "Knowledge")
        self.tabs.addTab(SimulatorPanel(), "Simulation")

        self.setCentralWidget(self.tabs)