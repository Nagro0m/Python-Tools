from models.loot import Loot
from PySide2.QtWidgets import *
from PySide2.QtGui import *

class Monster(QWidget):
    def __init__(self, _name : str, _level : int, _loot : Loot, _image : str = None):
        super().__init__()

        self.name = _name
        self.level = _level
        self.pv = _level
        self.loot : Loot = _loot
        self.image = _image

        _place_layout = QHBoxLayout()
        self.button = QPushButton(self.name)
        icon = QIcon("assets/icon.png")
        # icon = QIcon(_image)
        self.button.setIcon(icon)
        self.button.setCheckable(True)
        _place_layout.addWidget(self.button)
        self.setLayout(_place_layout)

    # return to json all info in this class
    def to_json(self):
        pass