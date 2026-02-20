from enum import Enum
from PySide2.QtWidgets import *
from PySide2.QtGui import *

class CharacterClasses(Enum):
    Artificer = 1
    Barbarian = 2
    Bard = 3
    Cleric = 4
    Druid = 5
    Fighter = 6
    Monk = 7
    Paladin = 8
    Ranger = 9
    Rogue = 10
    Sorcerer = 11
    Warlock = 12
    Wizard = 13
    MAX = 14

class Character(QWidget):
    def __init__(self, _name : str, _level : int, _class : CharacterClasses = CharacterClasses.Artificer, _image : str = None):
        super().__init__()
        self.name = _name
        self.level = _level
        self.chara_class : CharacterClasses = _class
        self.image = _image

        _place_layout = QHBoxLayout()
        self.button = QPushButton(self.name)

        icon = QIcon("assets/icon.png")
        self.button.setIcon(icon)
        self.button.setCheckable(True)

        _place_layout.addWidget(self.button)
        self.setLayout(_place_layout)

        
    # return to json all info in this class
    def to_json(self):
        pass