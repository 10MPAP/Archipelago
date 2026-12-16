import settings
from typing import List, Dict, Any
from BaseClasses import Item, Location, Tutorial, ItemClassification, Region
from worlds.AutoWorld import WebWorld, World

class TMPAPLocation(Location):
    game: str = "10 Million Pixels"

class TMPAPItem(Item):
    game: str = "10 Million Pixels"

class TMPAPWeb(WebWorld):
    tutorials = [
        Tutorial(
            tutorial_name="Multiworld Setup Guide",
            description="A guide to setting up the 10 Million Pixels AP mod for Archipelago multiworld games.",
            language="English",
            file_name="setup_en.md",
            link="setup/en",
            authors=["Sockeeeee, TylerJG92"]
        )
    ]
    theme = "grass"
    game = "10 Million Pixels"
    #option_groups = 
    #option_presets = 

#class TMPAPSettings(settings.Group):
    #"""probably dont need this"""

class TMPAPWorld(World):
    """
    game descripton goes here
    """
    game = "10 Million Pixels"
    web = TMPAPWeb()