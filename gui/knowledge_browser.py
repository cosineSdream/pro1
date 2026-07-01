import json
from PySide6.QtWidgets import (QWidget, QHBoxLayout, QTreeWidget, QTreeWidgetItem,
                               QVBoxLayout, QLabel, QScrollArea, QFrame)
from PySide6.QtCore import Qt
from .formula_renderer import render_formula

class KnowledgeBrowser(QWidget):
    def __init__(self):
        super().__init__()
        self.data = None
        self.load_data()
        self.init_ui()

    def load_data(self):
        with open('data/knowledge_base.json', 'r', encoding='utf-8') as f:
            self.data = json.load(f)

    def init_ui(self):
        main_layout = QHBoxLayout(self)

        # 左侧分类树
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setFixedWidth(200)
        self.tree.currentItemChanged.connect(self.on_topic_selected)
        main_layout.addWidget(self.tree)

        # 右侧详情区
        self.detail_area = QScrollArea()
        self.detail_area.setWidgetResizable(True)
        self.detail_widget = QWidget()
        self.detail_layout = QVBoxLayout(self.detail_widget)
        self.detail_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.title_label = QLabel()
        self.title_label.setObjectName("titleLabel")
        self.title_label.setWordWrap(True)

        self.formula_label = QLabel()
        self.formula_label.setObjectName("formulaLabel")
        self.formula_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.explanation_label = QLabel()
        self.explanation_label.setWordWrap(True)

        self.detail_layout.addWidget(self.title_label)
        self.detail_layout.addWidget(self.formula_label)
        self.detail_layout.addWidget(self.explanation_label)

        self.detail_area.setWidget(self.detail_widget)
        main_layout.addWidget(self.detail_area, stretch=1)

        self.populate_tree()

    def populate_tree(self):
        for category in self.data['categories']:
            cat_item = QTreeWidgetItem(self.tree, [category['name']])
            for topic in category['topics']:
                topic_item = QTreeWidgetItem(cat_item, [topic['title']])
                # 存储完整数据
                topic_item.setData(0, Qt.ItemDataRole.UserRole, topic)
            cat_item.setExpanded(True)

    def on_topic_selected(self, current, previous):
        if current is None:
            return
        data = current.data(0, Qt.ItemDataRole.UserRole)
        if data is None:
            return
        self.show_topic(data)

    def show_topic(self, topic):
        self.title_label.setText(topic['title'])
        # 渲染公式
        pixmap = render_formula(topic['formula'])
        self.formula_label.setPixmap(pixmap.scaledToWidth(400, Qt.TransformationMode.SmoothTransformation))
        self.explanation_label.setText(topic['explanation'])