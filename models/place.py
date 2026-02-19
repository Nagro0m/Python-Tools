from PySide2.QtWidgets import *
from PySide2.QtGui import *

class Place(QWidget):
    def __init__(self, _name : str, _description: str, _monsters, _image : str = None):
        super().__init__()

        self.name = _name
        self.description = _description
        self.monsters = _monsters
        self.image = _image

        # self.get_widget()
        _place_layout = QHBoxLayout()
        self.button = QPushButton(self.name)
        icon = QIcon("assets/icon.png")
        # icon = QIcon(_image)
        self.button.setIcon(icon)
        self.button.setCheckable(True)
        _place_layout.addWidget(self.button)
        self.setLayout(_place_layout)

    def get_widget(self):
        pass

    # return to json all info in this class
    def to_json(self):
        pass