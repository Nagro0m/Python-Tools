from PySide2.QtWidgets import *
from PySide2.QtCore import *
from widgets.display_list_widget import DisplayList
from widgets.pop_up_widget import PopUp

class PlacePage(QWidget):
    def __init__(self, parent):
        super().__init__(parent)
        self.owner = parent
        self.place = parent.manager.place.all_place[0]

        main_layout = QHBoxLayout(self)

        self.left_layout = QVBoxLayout()
        self.right_layout = QVBoxLayout()

        # Left Side
        self.display_left_layout()

        # Right side
        self.top_widget = QWidget()
        self.bottom_widget = QWidget()

        self.right_top_layout = QVBoxLayout()
        self.right_bottom_layout = QVBoxLayout()

        self.top_widget.setLayout(self.right_top_layout)
        self.bottom_widget.setLayout(self.right_bottom_layout)

        self.right_layout.addWidget(self.top_widget, 2)
        self.right_layout.addWidget(self.bottom_widget, 3)

        self.display_place_info()
        self.display_encounter_table()

        main_layout.addLayout(self.left_layout, 1)
        main_layout.addLayout(self.right_layout, 2)

        self.setLayout(main_layout)

    def display_left_layout(self):
        self.owner.clear_layout(self.left_layout)

        title = QLabel("Places")
        title.setObjectName("h2")

        self.add_button = QPushButton("+ Add a Place")
        self.add_button.clicked.connect(self.on_add_place)

        list = DisplayList(self.owner.manager.place.all_place)
        self.subscribe_to_all_place_buttons(self.owner.manager.place.all_place)

        add_layout = QHBoxLayout()
        add_layout.addWidget(title)
        add_layout.addStretch()
        add_layout.addWidget(self.add_button)

        self.left_layout.addLayout(add_layout)
        self.left_layout.addWidget(list)
        self.left_layout.addStretch()

    def display_place_info(self):
        self.owner.clear_layout(self.right_top_layout)

        label = QLabel(self.place.name)
        label.setObjectName("h2")

        description_name = QLabel("Description :")
        description_name.setObjectName("h3")

        self.description_value = QLineEdit(self.place.description)
        self.description_value.textChanged.connect(self.on_description_changed)
        self.description_value.setObjectName("h3")

        danger_layout = QHBoxLayout()
        danger_label = QLabel("Danger : ")
        danger_slider = QSlider(Qt.Horizontal)

        danger_layout.addWidget(danger_label)
        danger_layout.addWidget(danger_slider)

        self.right_top_layout.addWidget(label)
        self.right_top_layout.addSpacing(10)
        self.right_top_layout.addWidget(description_name)
        self.right_top_layout.addWidget(self.description_value)
        self.right_top_layout.addLayout(danger_layout)
        self.right_top_layout.addStretch()

    def display_encounter_table(self):
        self.owner.clear_layout(self.right_bottom_layout)

        label = QLabel("Encounter Table")
        button = QPushButton("+ Add")
        button.clicked.connect(self.on_add_encounter)

        self.encounter_table_list = DisplayList(self.place.monsters)

        title_layout = QHBoxLayout()
        title_layout.addWidget(label)
        title_layout.addStretch()
        title_layout.addWidget(button)

        self.right_bottom_layout.addWidget(self.owner.get_line())
        self.right_bottom_layout.addSpacing(10)
        self.right_bottom_layout.addLayout(title_layout)
        self.right_bottom_layout.addWidget(self.encounter_table_list)
        self.right_bottom_layout.addStretch()

    def subscribe_to_all_place_buttons(self, _list):
        for _place in _list:
            _place.button.clicked.connect(lambda checked=False, place=_place: self.on_button_clicked(place))

    def subscribe_to_all_monsters_buttons(self, _list):
        for _monster in _list:
            _monster.button.clicked.connect(lambda checked=False, monster=_monster: self.on_monster_selected(monster))

    def on_button_clicked(self, _place):
        self.place = _place
        print(_place.name)
        self.display_place_info()
        self.display_encounter_table()
        pass

    def on_add_place(self):
        label = QLabel("Add new Place")
        self.dialog_line_edit = QLineEdit()
        self.dialog_line_edit.setPlaceholderText("Dark Forest")
        self.pop_up = PopUp(self, [label, self.dialog_line_edit])
        self.pop_up.validate_button.clicked.connect(self.on_place_added)
        self.pop_up.exec_()
    
    def on_add_encounter(self):
        label = QLabel("Select the monster to add")
        self.monster_list = DisplayList(self.owner.manager.monster.all_monsters)
        self.subscribe_to_all_monsters_buttons(self.owner.manager.monster.all_monsters)

        self.pop_up = PopUp(self, [label, self.monster_list])
        self.pop_up.validate_button.clicked.connect(self.on_encouter_added)
        self.pop_up.exec_()

    def on_place_added(self):
        _new_place = self.dialog_line_edit.text()
        self.owner.manager.place.create_new_place(_new_place, "")
        print("New Place : " + _new_place)
        self.display_left_layout()
        self.display_place_info()
        self.display_encounter_table()

    def on_encouter_added(self):
        self.place.add_monster(self.selected_monster)
        self.display_left_layout()
        self.display_place_info()
        self.display_encounter_table()

    def on_monster_selected(self, _monster):
        self.selected_monster = _monster
        print(self.selected_monster.name)

    def on_description_changed(self):
        self.place.description = self.description_value.text()