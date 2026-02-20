from PySide2.QtWidgets import *
from PySide2.QtGui import *
from models.monster import Monster


class Place(QWidget):
    def __init__(self, _name: str, _description: str,
                 _monsters: list[Monster] = None,
                 _image: str = None):
        super().__init__()

        self.name = _name
        self.description = _description
        self.monsters: list[Monster] = _monsters if _monsters is not None else []
        self.image = _image

        _place_layout = QHBoxLayout()
        self.button = QPushButton(self.name)

        icon = QIcon("assets/icon.png")
        self.button.setIcon(icon)
        self.button.setCheckable(True)

        _place_layout.addWidget(self.button)
        self.setLayout(_place_layout)

    def add_monster(self, _monster: Monster):
        if _monster not in self.monsters:
            self.monsters.append(_monster)

    def to_json(self):
        return {
            "name": self.name,
            "description": self.description,
            "image": self.image,
            "monsters": [monster.to_json() for monster in self.monsters]
        }