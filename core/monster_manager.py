

# contient tout les players
from models.monster import Monster

# va regrouper toutes les campagnes

class MonsterManager():
    all_monsters: Monster = []

    def __init__(self):
        self.create_new_monster("Troll", 5)
        self.create_new_monster("Goblin", 2)
        self.create_new_monster("Small Spider", 1)
        self.create_new_monster("Giant Spider", 9)

    def create_new_monster(self, _name, _level = 0, _loot = None, _image = None):
        _monster = Monster(_name, _level, _loot, _image)
        self.all_monsters.append(_monster) #ajout du monster dans la liste

    def save_place(self):
        monster_save = ""
        for _monster in self.all_monsters:
            monster_save += _monster.to_json() #TODO Implement to_json work

