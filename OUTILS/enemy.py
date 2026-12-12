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
            "drop": [{"name":"Jelly","amount":3}],
<<<<<<< HEAD
=======
            "specialAbilities": [] # used in case the enemy has a special ability, eg. the undead that can revive after a few turns.
        },
        "rare": {
            "name": "Sticky Slime",
            "health": 25,
            "maxHealth": 25,
            "phyStrength": 7,
            "magicStrength": 0,
            "phyDefense": 0,
            "magicDefense": 0,
            "dodge": 0.25,
            "attacks": [{"name": "Bumpier Bump", "power": 7, "kind": "phy", "cost": {}}],
            "sprite": ascii.jellyCube,
            "drop": [{"name":"Jelly","amount":3}],
>>>>>>> origin/main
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
<<<<<<< HEAD
=======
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
>>>>>>> origin/main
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
<<<<<<< HEAD
=======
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
        "medium-rare": {
            "name": "Uglier skeleton",
            "health": 35,
            "maxHealth": 35,
            "phyStrength": 20,
            "magicStrength": 0,
            "phyDefense": 9,
            "magicDefense": 9,
            "dodge": 0.05,
            "attacks": [{"name": "TBD", "power": 10, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name":"bone","amount":1.5}],
>>>>>>> origin/main
            "specialAbilities": []
        }
    },
        "weak_plant": {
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
            "rare": {
                "name": "Scary Zombie",
                "health": 30,
                "maxHealth": 30,
                "phyStrength": 8,
                "magicStrength": 0,
                "phyDefense": 0,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Death Bite", "power": 10, "kind": "phy", "cost": {}}],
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
                "attacks": [{"name": "Crimson Slash", "power": 10, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [],
                "specialAbilities": [] #if charging mega, wont be able to do other things
            },
            "epic": {
                "name": "Dark Knight",
                "health": 70,
                "maxHealth": 70,
                "phyStrength": 40,
                "magicStrength": 0,
                "phyDefense": 30,
                "magicDefense": 30,
                "dodge": 0,
                "attacks": [{"name": "Slash Inferno", "power": 30, "kind": "magic", "cost": {}},{"name": "Brutality.", "power": 35, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"name":"dungeon_key","amount":1}],
                "specialAbilities": [] #immunte to weak attacks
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
                "specialAbilities": [] 
            },
        },
        "ninja": {
            "epic": {
                "name": "Mini-Ninja",
                "health": 30,
                "maxHealth": 30,
                "phyStrength": 20,
                "magicStrength": 0,
                "phyDefense": 7,
                "magicDefense": 10,
                "dodge": 0.5,
                "attacks": [{"name": "Samurai's Criss-Cross Apple Sauce", "power": 20, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [],
                "specialAbilities": [] 
            },
        },
        "pirate": {
            "epic": {
                "name": "Pirate",
                "health": 50,
                "maxHealth": 50,
                "phyStrength": 30,
                "magicStrength": 0,
                "phyDefense": 5,
                "magicDefense": 20,
                "dodge": 0.1,
                "attacks": [{"name": "Poisoned Salmon", "power": 30, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"name":"Rage Chilli","amount":1,"chance":1}],
                "specialAbilities": [] 
            },
        },
        "ghost": {
            "epic": {
                "name": "Ghosty",
                "health": 25,
                "maxHealth": 25,
                "phyStrength": 0,
                "magicStrength": 25,
                "phyDefense": 1000,
                "magicDefense": 10,
                "dodge": 0.5,
                "attacks": [{"name": "Haunt", "power": 20, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"name":"Health Potion","amount":1,"chance":0.5}],
                "specialAbilities": [] 
            },
        },
        "undead": {
            "epic": {
                "name": "Undead",
                "health": 35,
                "maxHealth": 35,
                "phyStrength": 17,
                "magicStrength": 0,
                "phyDefense": 1000,
                "magicDefense": 10,
                "dodge": 0.5,
                "attacks": [{"name": "Haunt", "power": 20, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"name":"Health Potion","amount":1,"chance":0.5}],
                "specialAbilities": ["Revival"] 
                
            },
        },
        "dummy": {
            "rare": {
                "name": "Dummy",
                "health": 100,
                "maxHealth": 100,
                "phyStrength": 0,
                "magicStrength": 0,
                "phyDefense": 0,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Breathe", "power": 0, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"name":"Health Potion","amount":1,"chance":0.5}],
                "specialAbilities": [] #immune to unspecial atk 
                
            },
        },
            "boss": {
            "rare": {
                "name": "BIG THIEF AUTO",
                "health": 200,
                "maxHealth": 200,
                "phyStrength": 80,
                "magicStrength": 60,
                "phyDefense": 30,
                "magicDefense": 30,
                "dodge": 0.2,
                "attacks": [{"name": "FATALITY.", "power": 30, "kind": "phy", "cost": {}}],
                "sprite": None,
                "drop": [{"name":"Health Potion","amount":1,"chance":0.5}],
                "specialAbilities": [] #spawn minions every 2 turns 
                
            },
        },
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