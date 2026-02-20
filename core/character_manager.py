# contient tout les players
from models.character import Character

# va regrouper toutes les campagnes

class CharacterManager():
    all_character: Character = []

    def __init__(self):
        self.create_new_character("Arthas", 5, None, None)
        self.create_new_character("Luna", 3, None, None)
        self.create_new_character("Borin", 4, None, None)
        self.create_new_character("Elya", 2, None, None)

    def create_new_character(self, _name, _level, _class, _image):
        character = Character(_name, _level, _class, _image)
        self.all_character.append(character) #ajout du chara dans la liste

    def save_character(self):
        character_save = ""
        for _character in self.all_character:
            character_save += _character.to_json() #TODO Implement to_json work

