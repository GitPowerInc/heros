from OUTILS.item import *
import ASCII.ascii_enemies as ascii

#randomized stats

enemy_dict = {
    "jellycube": {
        "common": {
            "name": "Jelly Cube",
            "health": 16,
            "maxHealth": 16,
            "phyStrength": 2,
            "magicStrength": 0,
            "phyDefense": 0,
            "magicDefense": 0,
            "dodge": 0,
            "attacks": [{"name": "Bump", "power": 0.0, "kind": "phy", "cost": {}}],
            "sprite": ascii.jellyCube,
            "drop": [{"name":"Jelly","number":3}],
            "specialAbilities": [] # used in case the enemy has a special ability, eg. the undead that can revive after a few turns.
        },
    },
    "goblin": {
        "common": {"name":"Mini goblin","health": 8, "maxHealth":8, "phyStrength": 0.5, "magicStrengh": 0.5, "phyDefense": 0.2, "magicDefense": 1, "dodge": 0.05, "goldGiven": 2, "drop": {"goblin's tooth":0.6}, "specialAbilities": []},
    },
    "skeleton": {
        "common": {"name":"Baby skeleton","health": 8, "maxHealth":8, "phyStrength": 0.5, "magicStrengh": 0.5, "phyDefense": 1, "magicDefense": 0.2, "dodge": 0.05, "goldGiven": 2, "drop": {"rib":0.6}, "specialAbilities": []},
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