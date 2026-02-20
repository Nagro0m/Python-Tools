from PySide2.QtWidgets import *

class DisplayList(QWidget):
    def __init__(self, _widget_list):
        super().__init__()
        self.widget_list = _widget_list

        main_layout = QHBoxLayout(self)

        scroll_box = QScrollArea()
        scroll_box.setWidgetResizable(True)

        container = QWidget()
        scroll_layout = QVBoxLayout(container)

        self.group = QButtonGroup(self)
        self.group.setExclusive(True)
        if (_widget_list != None):
            for _widget in _widget_list:
                scroll_layout.addWidget(_widget)
                self.group.addButton(_widget.button)

        scroll_layout.addStretch()

        scroll_box.setWidget(container)
        
        main_layout.addWidget(scroll_box)