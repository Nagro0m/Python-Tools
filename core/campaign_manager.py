from models.campaign import Campaign

# va regrouper toutes les campagnes

class CampaignManager():
    all_campaigns : Campaign = []
    current_edited_campaign = 0

    def __init__(self):
        self.create_new_campaign("Les Terres Oubliées", None, None)
        self.create_new_campaign("La Malédiction du Donjon", None, None)
        self.create_new_campaign("L'Empire Brisé", None, None)


    def create_new_campaign(self, _name, _places, _characters):
        campaign = Campaign(_name, _places, _characters)
        self.all_campaigns.append(campaign) #ajout de la campagne dans la liste
        self.current_edited_campaign = self.all_campaigns.index(campaign) # on change la campagne en édition vers la nouvelle
        # TODO voir pour mettre un event afin de faire le changement

    def select_campaign(self, _index):
        self.current_edited_campaign = _index
        return self.all_campaigns[_index]
    
    
    def save_campaign(self):
        campaign_save = ""
        for _campaign in self.all_campaigns:
            campaign_save += _campaign.to_json() #TODO Implement to_json work

