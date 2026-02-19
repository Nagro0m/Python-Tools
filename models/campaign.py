class Campaign():
    def __init__(self, _name, _places, _characters):
        self.name = _name
        self.places = _places
        self.characters = _characters

    # return to json all info in this class
    def to_json(self):
        return ""