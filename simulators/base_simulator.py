from PySide6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class BaseSimulator(QWidget):
    """
    所有模拟器的基类，提供一个 matplotlib 画布和重置方法
    """
    def __init__(self):
        super().__init__()
        self.figure = Figure(figsize=(6, 4), facecolor='#1e1e2e')
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        self.ax.set_facecolor('#1e1e2e')
        self.ax.tick_params(colors='#cdd6f4')
        self.ax.spines['bottom'].set_color('#45475a')
        self.ax.spines['left'].set_color('#45475a')
        self.ax.xaxis.label.set_color('#cdd6f4')
        self.ax.yaxis.label.set_color('#cdd6f4')

        layout = QVBoxLayout(self)
        layout.addWidget(self.canvas)
        self.init_controls()

    def init_controls(self):
        """子类重写以添加滑块等控件"""
        pass

    def update_plot(self):
        """子类重写以更新图形"""
        pass