from PySide2.QtWidgets import *
from PySide2.QtCore import *
from widgets.display_list_widget import DisplayList
from core.place_manager import PlaceManager
from widgets.pop_up_widget import PopUp

class PlacePage(QWidget):
    def __init__(self, parent):
        super().__init__(parent)
        self.owner = parent
        self.place = parent.manager.place.all_place[0]

        main_layout = QHBoxLayout()
        self.left_layout = QVBoxLayout()
        self.right_layout = QVBoxLayout()

                
        # Left Side
        self.display_left_layout()


        # Right side
        self.top_widget = QWidget()
        self.bottom_widget = QWidget()

        self.right_top_layout = QVBoxLayout(self.top_widget)
        self.right_bottom_layout = QVBoxLayout(self.bottom_widget)

        self.right_layout.addWidget(self.top_widget, 1)
        self.right_layout.addWidget(self.bottom_widget, 1)

        # self.right_layout.addLayout(self.right_top_layout, 1)
        # self.right_layout.addLayout(self.right_bottom_layout, 1)

        self.display_place_info()
        self.right_layout.SetMaximumSize= 50
        self.display_encounter_table()
        main_layout.addLayout(self.left_layout)
        main_layout.addLayout(self.right_layout)
        self.setLayout(main_layout)

    def display_left_layout(self):
        self.owner.clear_layout(self.left_layout)
        title = QLabel("Places")
        title.setObjectName("h2")

        self.add_button = QPushButton("+ Add a Place")
        self.add_button.clicked.connect(self.on_add_place)
        list = DisplayList(self.owner.manager.place.all_place)
        self.subscribe_to_all_place_buttons(self.owner.manager.place.all_place)    

        self.left_layout.addWidget(self.add_button)
        self.left_layout.addWidget(title)
        self.left_layout.addWidget(list)
    
    def display_place_info(self):
        self.owner.clear_layout(self.right_top_layout)
        label = QLabel(self.place.name)
        label.setObjectName("h2")

        # image = image de _place.image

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
        self.right_top_layout.addWidget(description_name)
        self.right_top_layout.addWidget(self.description_value)
        self.right_top_layout.addLayout(danger_layout)

    def display_encounter_table(self):
        self.owner.clear_layout(self.right_bottom_layout)
        self.place.monsters
        label = QLabel("Encounter Table")
        button = QPushButton("+ Add")
        button.clicked.connect(self.on_add_encounter)
        title_layout = QHBoxLayout()
        title_layout.addWidget(label)
        title_layout.addWidget(button)

        self.right_bottom_layout.addWidget(self.owner.get_line())
        self.right_bottom_layout.addLayout(title_layout)

    def subscribe_to_all_place_buttons(self, _list):
        for _place in _list:
            _place.button.clicked.connect(lambda checked=False, place=_place: self.on_button_clicked(place))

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
        
        list = DisplayList(self.owner.manager.monster.all_monsters)

        self.pop_up = PopUp(self, [label, list])
        # self.pop_up.validate_button.clicked.connect(self.on_place_added)
        self.pop_up.exec_()

    def on_place_added(self):
        _new_place = self.dialog_line_edit.text()
        self.owner.manager.place.create_new_place(_new_place, "")
        print("New Place : " + _new_place)
        self.display_left_layout()
        self.display_place_info()
        self.display_encounter_table()

    def on_description_changed(self):
        self.place.description = self.description_value.text()
