import numpy as np
from PySide6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout,
                               QLabel, QSlider, QPushButton)
from PySide6.QtCore import Qt
from .base_simulator import BaseSimulator

class DerivativeSim(BaseSimulator):
    def __init__(self):
        self.func = lambda x: x**2
        self.deriv = lambda x: 2*x
        self.h = 1.0
        self.x0 = 1.0
        super().__init__()

    def init_controls(self):
        control_widget = QWidget()
        control_layout = QVBoxLayout(control_widget)

        # h 滑块
        h_layout = QHBoxLayout()
        h_layout.addWidget(QLabel("h:"))
        self.h_slider = QSlider(Qt.Orientation.Horizontal)
        self.h_slider.setRange(1, 100)  # h 从 0.01 到 1.0
        self.h_slider.setValue(100)
        self.h_slider.valueChanged.connect(self.on_h_changed)
        self.h_label = QLabel("1.00")
        h_layout.addWidget(self.h_slider)
        h_layout.addWidget(self.h_label)
        control_layout.addLayout(h_layout)

        # x0 滑块
        x_layout = QHBoxLayout()
        x_layout.addWidget(QLabel("x₀:"))
        self.x_slider = QSlider(Qt.Orientation.Horizontal)
        self.x_slider.setRange(-30, 30)  # -3.0 到 3.0
        self.x_slider.setValue(10)
        self.x_slider.valueChanged.connect(self.on_x_changed)
        self.x_label = QLabel("1.0")
        x_layout.addWidget(self.x_slider)
        x_layout.addWidget(self.x_label)
        control_layout.addLayout(x_layout)

        # 重置按钮
        self.reset_btn = QPushButton("Reset")
        self.reset_btn.clicked.connect(self.reset)
        control_layout.addWidget(self.reset_btn)

        self.layout().addWidget(control_widget)

        # 初始绘图
        self.update_plot()

    def on_h_changed(self, value):
        self.h = value / 100.0
        self.h_label.setText(f"{self.h:.2f}")
        self.update_plot()

    def on_x_changed(self, value):
        self.x0 = value / 10.0
        self.x_label.setText(f"{self.x0:.1f}")
        self.update_plot()

    def reset(self):
        self.h_slider.setValue(100)
        self.x_slider.setValue(10)
        # 滑块改变会自动调用更新

    def update_plot(self):
        self.ax.clear()
        self.ax.set_facecolor('#1e1e2e')
        self.ax.tick_params(colors='#cdd6f4')
        for spine in self.ax.spines.values():
            spine.set_color('#45475a')

        # 生成 x 范围
        x = np.linspace(-3, 3, 400)
        y = self.func(x)

        # 主函数曲线
        self.ax.plot(x, y, color='#89b4fa', linewidth=2, label='f(x) = x²')

        # 切线（导数）
        x_tan = np.linspace(self.x0-1, self.x0+1, 100)
        y_tan = self.func(self.x0) + self.deriv(self.x0)*(x_tan - self.x0)
        self.ax.plot(x_tan, y_tan, color='#f38ba8', linestyle='--', linewidth=1.5, label="Tangent")

        # 割线
        y_secant = self.func(self.x0) + (self.func(self.x0+self.h)-self.func(self.x0))/self.h * (x_tan - self.x0)
        self.ax.plot(x_tan, y_secant, color='#a6e3a1', linestyle=':', linewidth=1.5, label="Secant (h={:.2f})".format(self.h))

        # 标记点
        self.ax.plot(self.x0, self.func(self.x0), 'o', color='#f9e2af', markersize=6)
        self.ax.plot(self.x0+self.h, self.func(self.x0+self.h), 'o', color='#f9e2af', markersize=6)

        # 图例
        self.ax.legend(facecolor='#313244', edgecolor='#45475a', labelcolor='#cdd6f4')

        self.ax.set_xlim(-3, 3)
        self.ax.set_ylim(-2, 8)
        self.ax.set_xlabel('x')
        self.ax.set_ylabel('y')
        self.ax.grid(True, alpha=0.2, color='#45475a')

        self.canvas.draw()