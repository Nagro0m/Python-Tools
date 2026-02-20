from core import campaign_manager, character_manager, loot_manager, monster_manager, place_manager

class MainManager():


    def __init__(self):
        self.campaign : campaign_manager.CampaignManager = campaign_manager.CampaignManager()
        self.character : character_manager.CharacterManager = character_manager.CharacterManager()
        # self.loot = loot_manager.LootManager()
        self.monster : monster_manager.MonsterManager = monster_manager.MonsterManager()
        self.place : place_manager.PlaceManager = place_manager.PlaceManager()