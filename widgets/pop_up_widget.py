from PySide2.QtWidgets import *
from PySide2.QtCore import *
from PySide2 import QtCore

class PopUp(QDialog):
    def __init__(self, _owner, _all_widgets):
        super().__init__()


        self.owner = _owner
        _main_layout = QVBoxLayout()
        _validate_button = QHBoxLayout()

        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.close)
        
        self.validate_button = QPushButton("Validate")
        self.validate_button.clicked.connect(self.close)
        for _widget in _all_widgets:
            _main_layout.addWidget(_widget)

        _validate_button.addWidget(self.cancel_button)
        _validate_button.addWidget(self.validate_button)
        _main_layout.addLayout(_validate_button)
        self.setLayout(_main_layout)