from OUTILS.item import *
import ASCII.ascii_enemies as ascii

#randomized stats

enemyDict = {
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
        "common": {
            "name": "Mini goblin",
            "health": 8,
            "maxHealth": 8,
            "phyStrength": 2,
            "magicStrength": 2,
            "phyDefense": 3,
            "magicDefense": 1,
            "dodge": 0.05,
            "attacks": [{"name": "TBD", "power": 3, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name":"goblin's tooth","number":1.5}],
            "specialAbilities": []
        }
    },
    "skeleton": {
        "common": {
            "name": "Baby skeleton",
            "health": 8,
            "maxHealth": 8,
            "phyStrength": 2,
            "magicStrength": 2,
            "phyDefense": 1,
            "magicDefense": 3,
            "dodge": 0.05,
            "attacks": [{"name": "TBD", "power": 3, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name":"bone","number":1.5}],
            "specialAbilities": []
        }
    }
}

def buildEnemy(name:str, rarity:str)->dict:
    res:dict = {} #returns empty if no corresponding enemy found
    if name in enemyDict and rarity in enemyDict[name]:
        entry:dict = enemyDict[name][rarity]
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