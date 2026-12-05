from OUTILS.item import *
from ASCII.ascii_enemies import *

#randomized stats

enemy_dict = {
    "jellycube": {
        "common": {
            "name": "Jelly Cube",
            "maxHealth": 16,
            "phyStrength": 2,
            "magicStrength": 0,
            "phyDefense": 1,
            "magicDefense": 0,
            "dodge": 0,
            "attacks": [{"name": "Bump", "power": 0.0, "kind": "phy", "cost": {}}],
            "sprite": jelly,
        },
    },
    "goblin": {
        "common": {"name":"Mini goblin","health": 8, "maxHealth":8, "phyStrength": 0.5, "magicStrengh": 0.5, "phyDefense": 0.2, "magicDefense": 1, "phyDodge": 0.03, "magicDodge": 0.1, "goldGiven": 2, "drop": {"goblin's tooth":0.6}, "specialAbilities": []},
    },
    "skeleton": {
        "common": {"name":"Baby skeleton","health": 8, "maxHealth":8, "phyStrength": 0.5, "magicStrengh": 0.5, "phyDefense": 1, "magicDefense": 0.2, "phyDodge": 0.1, "magicDodge": 0.03, "goldGiven": 2, "drop": {"rib":0.6}, "specialAbilities": []},
    }
}

def buildEnemy(name:str, rarity:str)->dict:
    res:dict = {} #returns empty if no corresponding enemy found
    if name in enemy_dict and rarity in enemy_dict[name]:
        entry:dict = enemy_dict[name][rarity]
        res = {
            "name": entry["name"],
            "health": entry["maxHealth"],
            "maxHealth": entry["maxHealth"],
            "phyStrength": entry["phyStrength"],
            "magicStrength": entry["magicStrength"],
            "phyDefense": entry["phyDefense"],
            "magicDefense": entry["magicDefense"],
            "dodge": entry["dodge"],
            "attacks": entry["attacks"],
            "sprite": entry["sprite"],
            "lastHit": 0,
            "lastMissed": False,
        }
    return res