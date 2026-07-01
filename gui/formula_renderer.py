import matplotlib
matplotlib.use('Agg')  # 非交互式后端，用于生成图片
import matplotlib.pyplot as plt
from PySide6.QtGui import QPixmap
from PySide6.QtCore import QByteArray, QBuffer
from io import BytesIO

def render_formula(latex: str, fontsize=16, dpi=100, color='#cdd6f4') -> QPixmap:
    """
    使用 matplotlib 的 mathtext 渲染 LaTeX 公式为 QPixmap
    """
    fig, ax = plt.subplots(figsize=(0.01, 0.01))
    # 设置透明背景
    fig.patch.set_alpha(0)
    ax.axis('off')

    # 渲染公式文本
    text = ax.text(0.5, 0.5, f"${latex}$",
                   fontsize=fontsize,
                   color=color,
                   ha='center', va='center',
                   transform=ax.transAxes)

    # 自动调整图形大小
    fig.canvas.draw()
    bbox = text.get_window_extent(renderer=fig.canvas.get_renderer())
    bbox = bbox.transformed(fig.dpi_scale_trans.inverted())
    width, height = bbox.width * dpi, bbox.height * dpi

    plt.close(fig)

    # 重新创建适应大小的图形
    fig, ax = plt.subplots(figsize=(width/dpi, height/dpi), dpi=dpi)
    fig.patch.set_alpha(0)
    ax.axis('off')
    ax.text(0.5, 0.5, f"${latex}$",
            fontsize=fontsize,
            color=color,
            ha='center', va='center',
            transform=ax.transAxes)

    buf = BytesIO()
    fig.savefig(buf, format='png', transparent=True, dpi=dpi, bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)

    buf.seek(0)
    pixmap = QPixmap()
    pixmap.loadFromData(buf.read(), 'PNG')
    return pixmap