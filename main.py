from PySide2.QtWidgets import *
from pathlib import Path
from pages import character_page, loot_page, monster_page, place_page
from widgets import campaign_widget, display_list_widget
from core.main_manager import MainManager
import sys
from widgets.display_list_widget import DisplayList
from widgets.pop_up_widget import PopUp

class DnDHome(QMainWindow):
    def __init__(self):
        super().__init__()
        self.manager = MainManager()

        self.init_app()
        self.aspect_ratio = 16 / 9
        self.resize(960, 540)
        self.setStyleSheet(Path("style.qss").read_text())
        

    def init_app(self):
        _central_widget = QWidget()
        # #####Layouts#####

        self.global_layout = QVBoxLayout() # mettre la partie titre + sauvegarde et autres infos et en dessous le content
        self.main_layout = QHBoxLayout() # tout ce qui sera dans la partie centrale

        self.test_layout = QHBoxLayout()

        self.header_layout = QHBoxLayout()
        self.content_layout = QHBoxLayout()
        self.campaign_layout = QVBoxLayout()

        title = QLabel("Créateur de Campagnes D&D")
        title.setObjectName("h1")
        self.header_layout.addWidget(title)

        # ! self.show_test_components()

        # #####Tabs#####
        self.tab_widget = QTabWidget()
        self.tab_widget.addTab(place_page.PlacePage(self), "Places")
        self.tab_widget.addTab(character_page.CharacterPage(self), "Characters")
        self.tab_widget.addTab(monster_page.MonsterPage(self), "Monsters")
        self.tab_widget.addTab(loot_page.LootPage(self), "Loots")

        self.content_layout.addWidget(self.tab_widget)


        self.display_all_players_in_campaign()

        self.main_layout.addLayout(self.campaign_layout, 1)
        self.main_layout.addLayout(self.content_layout, 3)

        self.global_layout.addLayout(self.header_layout)
        self.global_layout.addLayout(self.test_layout)
        self.global_layout.addLayout(self.main_layout)

        _central_widget.setLayout(self.global_layout)
        self.setCentralWidget(_central_widget)

    def show_test_components(self):
        title = QLabel("H1")
        title.setObjectName("h1")
        self.test_layout.addWidget(title)

        title = QLabel("H2")
        title.setObjectName("h2")
        self.test_layout.addWidget(title)

        title = QLabel("H3")
        title.setObjectName("h3")
        self.test_layout.addWidget(title)

        title = QLabel("H4")
        title.setObjectName("h4")
        self.test_layout.addWidget(title)

    def get_line(self):
        line = QFrame()
        line.setFrameShape(QFrame.HLine)   # Ligne horizontale
        line.setFrameShadow(QFrame.Sunken) 
        return line

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)

            widget = item.widget()
            if widget is not None:
                widget.deleteLater()
            else:
                # Si c’est un sous-layout
                sub_layout = item.layout()
                if sub_layout is not None:
                    self.clear_layout(sub_layout)

    def display_all_campaign(self):
        pass

    def display_all_players_in_campaign(self):
        self.clear_layout(self.campaign_layout)

        label = QLabel("Characters")
        button = QPushButton("+ Add")
        button.clicked.connect(self.on_add_player)

        self.characters_list = DisplayList(self.manager.campaign.select_campaign(0).characters)

        title_layout = QHBoxLayout()
        title_layout.addWidget(label)
        title_layout.addStretch()
        title_layout.addWidget(button)

        self.campaign_layout.addSpacing(10)
        self.campaign_layout.addLayout(title_layout)
        self.campaign_layout.addWidget(self.characters_list)
        self.campaign_layout.addStretch()

    def on_add_player(self):
        label = QLabel("Select the character to add")
        self.chara_list = DisplayList(self.manager.character.all_character)
        self.subscribe_to_all_characters_buttons(self.manager.character.all_character)

        self.pop_up = PopUp(self, [label, self.chara_list])
        self.pop_up.validate_button.clicked.connect(self.on_player_added)
        self.pop_up.exec_()

    def subscribe_to_all_characters_buttons(self, _chara):
        self.current_chara = _chara

    def on_player_added(self):
        self.manager.campaign.select_campaign(0).add_chara(self.current_chara)
        self.display_all_players_in_campaign()

app = QApplication(sys.argv)
window = DnDHome()
window.show()
app.exec_()