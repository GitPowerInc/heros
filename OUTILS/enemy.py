from OUTILS.item import *

#randomized stats

enemy_dict = {
    "jellycube": {
        "common": {"name":"common Jelly cube","health": 20, "maxHealth":20, "phyStrength": 0, "magicStrengh": 0, "phyDefense": 3, "magicDefense": 1, "phyDodge": 0, "magicDodge": 0, "goldGiven": 2, "drop": {"jelly":3}, "specialAbilities": ["noAttack"]},
    },
    "goblin": {
        "common": {"name":"Mini goblin","health": 8, "maxHealth":8, "phyStrength": 0.5, "magicStrengh": 0.5, "phyDefense": 0.2, "magicDefense": 1, "phyDodge": 0.03, "magicDodge": 0.1, "goldGiven": 2, "drop": {"goblin's tooth":0.6}, "specialAbilities": []},
    },
    "skeleton": {
        "common": {"name":"Baby skeleton","health": 8, "maxHealth":8, "phyStrength": 0.5, "magicStrengh": 0.5, "phyDefense": 1, "magicDefense": 0.2, "phyDodge": 0.1, "magicDodge": 0.03, "goldGiven": 2, "drop": {"rib":0.6}, "specialAbilities": []},
    }
}