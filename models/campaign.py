from models.character import Character

class Campaign():
    def __init__(self, _name, _places, _characters):
        self.name = _name
        self.all_place = _places
        self.characters: list[Character] = _characters if _characters is not None else []

    def add_chara(self, _chara):
        if _chara not in self.characters:
            self.characters.append(_chara)

    # return to json all info in this class
    def to_json(self):
        return ""