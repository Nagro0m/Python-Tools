from PySide2.QtWidgets import *

class DisplayList(QWidget):
    def __init__(self, _widget_list):
        super().__init__()
        self.widget_list = _widget_list
        main_layout = QHBoxLayout()

        scroll_box = QScrollArea()
        scroll_layout = QVBoxLayout()
        scroll_box.setLayout(scroll_layout)

        self.group = QButtonGroup(self)
        self.group.setExclusive(True)

        for _widget in _widget_list:
            scroll_layout.addWidget(_widget)
            self.group.addButton(_widget.button)
            
        scroll_layout.addStretch()
        main_layout.addWidget(scroll_box)
        self.setLayout(main_layout)

