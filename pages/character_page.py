from PySide2.QtWidgets import *
from widgets.display_list_widget import DisplayList
from widgets.pop_up_widget import PopUp


class CharacterPage(QWidget):
    def __init__(self, parent):
        super().__init__(parent)
        self.owner = parent

        main_layout = QHBoxLayout(self)
        self.left_layout = QVBoxLayout()
        self.right_layout = QVBoxLayout()

        self.display_left_layout()

        main_layout.addLayout(self.left_layout, 1)
        main_layout.addLayout(self.right_layout, 2)

        self.setLayout(main_layout)


    def display_left_layout(self):
        self.owner.clear_layout(self.left_layout)

        title = QLabel("Characters")
        title.setObjectName("h2")
        
        self.add_button = QPushButton("+ Add a Character")
        # self.add_button.clicked.connect(self.on_add_place)

        list = DisplayList(self.owner.manager.character.all_character)
        self.subscribe_to_all_place_buttons(self.owner.manager.character.all_character)

        add_layout = QHBoxLayout()
        add_layout.addWidget(title)
        add_layout.addStretch()
        add_layout.addWidget(self.add_button)

        self.left_layout.addLayout(add_layout)
        self.left_layout.addWidget(list)
        self.left_layout.addStretch()

    def subscribe_to_all_place_buttons(self, _list):
        for _character in _list:
            _character.button.clicked.connect(lambda checked=False, character=_character: self.on_button_clicked(character))

    def on_button_clicked(self, _value):
        pass

