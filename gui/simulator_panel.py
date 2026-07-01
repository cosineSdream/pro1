from PySide6.QtWidgets import QWidget, QVBoxLayout, QComboBox, QStackedWidget
from simulators import DerivativeSim

class SimulatorPanel(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        # 选择模拟器
        self.sim_selector = QComboBox()
        self.sim_selector.addItem("Derivative Definition (x²)")
        # 未来可添加更多："Integral (Riemann Sum)", "Limit visualization" 等
        self.sim_selector.currentIndexChanged.connect(self.switch_simulator)
        layout.addWidget(self.sim_selector)

        # 堆叠页面
        self.stack = QStackedWidget()
        self.sims = {
            0: DerivativeSim()
        }
        for sim in self.sims.values():
            self.stack.addWidget(sim)

        layout.addWidget(self.stack)
        self.stack.setCurrentIndex(0)

    def switch_simulator(self, index):
        if index in self.sims:
            self.stack.setCurrentWidget(self.sims[index])