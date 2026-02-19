
# contient tout les players
from models.place import Place

# va regrouper toutes les campagnes

class PlaceManager():
    all_place: Place = []

    def __init__(self):
        self.create_new_place("Foret Sombre", "Une forêt dense et mystérieuse")
        self.create_new_place("Donjon Abandonné", "Une donjon abandonné")
        self.create_new_place("Village de bord de mer", "Un village en bord de mer")
        self.create_new_place("Caverne du troll", "Une grande caverne d'un troll")

    def create_new_place(self, _name, _description, _monster = None, _image = None):
        place = Place(_name, _description, None)
        self.all_place.append(place) #ajout du chara dans la liste

    def save_place(self):
        place_save = ""
        for _place in self.all_place:
            place_save += _place.to_json() #TODO Implement to_json work

