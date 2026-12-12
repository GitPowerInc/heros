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
            "drop": [{"name":"Jelly","amount":3}],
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
            "drop": [{"name":"goblin's tooth","amount":1.5}],
            "specialAbilities": []
        },
        "rare": {
            "name": "Golden goblin",
            "health": 50,
            "maxHealth": 50,
            "phyStrength": 0,
            "magicStrength": 0,
            "phyDefense": 0,
            "magicDefense": 1,
            "dodge": 10,
            "attacks": [{"name": "Snort", "power": 0, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name":"goblin's tooth","amount":1.5}],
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
            "drop": [{"name":"bone","amount":1.5}],
            "specialAbilities": []
        },
        "uncommon": {
            "name": "Mini skeleton",
            "health": 12,
            "maxHealth": 12,
            "phyStrength": 10,
            "magicStrength": 0,
            "phyDefense": 5,
            "magicDefense": 5,
            "dodge": 0.05,
            "attacks": [{"name": "TBD", "power": 5, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [],
            "specialAbilities": []
        },
        "rare": {
            "name": "Ugly skeleton",
            "health": 20,
            "maxHealth": 20,
            "phyStrength": 15,
            "magicStrength": 0,
            "phyDefense": 7,
            "magicDefense": 7,
            "dodge": 0.05,
            "attacks": [{"name": "TBD", "power": 8, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name":"bone","amount":1.5}],
            "specialAbilities": []
        },
    },
        "weakened_plant": {
            "uncommon": {
                "name": "Evil Plant",
                "health": 10,
                "maxHealth": 10,
                "phyStrength": 4,
                "magicStrength": 3,
                "phyDefense": 0,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Devour", "power": 5, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"name":"","amount":3}],
                "specialAbilities": []
            },
        },
        "plant": {
            "uncommon": {
                "name": "Evil Plant",
                "health": 15,
                "maxHealth": 15,
                "phyStrength": 4,
                "magicStrength": 3,
                "phyDefense": 0,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Devour", "power": 5, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"name":"","amount":0}],
                "specialAbilities": []
            },
        },
        "zombie": {
            "common": {
                "name": "Zombie",
                "health": 7,
                "maxHealth": 7,
                "phyStrength": 3,
                "magicStrength": 1,
                "phyDefense": 0,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Death Bite", "power": 5, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [],
                "specialAbilities": []
            },
        },
        "knight": {
            "rare": {
                "name": "Corrupted Knight",
                "health": 35,
                "maxHealth": 35,
                "phyStrength": 6,
                "magicStrength": 0,
                "phyDefense": 5,
                "magicDefense": 5,
                "dodge": 0,
                "attacks": [{"name": "Crimson Slash", "power": 10, "kind": "phy", "cost": {}},{"name": "Charging Mass", "power": 7, "kind": "magic", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [],
                "specialAbilities": [] #if charging mega, wont be able to do other things
            },
        },
        "shadow": {
            "legendary": {
                "name": "Shadow",
                "health": 5,
                "maxHealth": 5,
                "phyStrength": 10,
                "magicStrength": 50,
                "phyDefense": 5,
                "magicDefense": 5,
                "dodge": 0,
                "attacks": [{"name": "Rabies", "power": 50, "kind": "magic", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [],
                "specialAbilities": []
            },
        },
        "witch": {
            "rare": {
                "name": "Shadow",
                "health": 25,
                "maxHealth": 25,
                "phyStrength": 5,
                "magicStrength": 15,
                "phyDefense": 0,
                "magicDefense": 7,
                "dodge": 0,
                "attacks": [{"name": "Medium Flame", "power": 15, "kind": "magic", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [],
                "specialAbilities": [] #todo: spawn 2 skeletons every 2 turns
            },
        },
        "bear": {
            "rare": {
                "name": "Wild bear",
                "health": 40,
                "maxHealth": 40,
                "phyStrength": 20,
                "magicStrength": 0,
                "phyDefense": 7,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Power Claw", "power": 15, "kind": "phy", "cost": {}}],
                "sprite": None,
                "drop": [],
                "specialAbilities": [] #todo: spawn 2 skeletons every 2 turns
            },
        },
        "cloaker": {
            "rare": {
                "name": "The Cloaker",
                "health": 30,
                "maxHealth": 30,
                "phyStrength": 20,
                "magicStrength": 0,
                "phyDefense": 7,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Power Claw", "power": 15, "kind": "phy", "cost": {}}],
                "sprite": None,
                "drop": [],
                "specialAbilities": [] #todo: spawn 2 skeletons every 2 turns
            },
        },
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