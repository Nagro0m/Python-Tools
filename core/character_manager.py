# contient tout les players
from models.character import Character

# va regrouper toutes les campagnes

class CharacterManager():
    all_character: Character = []

    def __init__(self):
        pass

    def create_new_character(self, _name, _places, _characters):
        character = Character(_name, _places, _characters)
        self.all_character.append(character) #ajout du chara dans la liste

    def save_character(self):
        character_save = ""
        for _character in self.all_character:
            character_save += _character.to_json() #TODO Implement to_json work

