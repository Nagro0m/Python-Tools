

class Loot():
    def __init__(self, _name, _image = None):
        self.name = _name
        self.image = _image
    
    def __str__(self):
        return f"{self.name}"
    
    # return to json all info in this class
    def to_json(self):
        pass