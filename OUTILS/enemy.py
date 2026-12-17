from OUTILS.item import *
import ASCII.ascii_enemies as ascii

#basically the stats for each enemy, sorted by name --> rarity.

enemy_dict = {
    "jellycube": {
        "common": {
            "name": "Jelly Cube",
            "health": 6,
            "maxHealth": 6,
            "phyStrength": 2,
            "magicStrength": 0,
            "phyDefense": 0,
            "magicDefense": 0,
            "dodge": 0,
            "attacks": [{"name": "Bump", "power": 0.0, "kind": "phy", "cost": {}}],
            "sprite": ascii.jellyCube, #this sprite thingy will be used in an interactive scene in stable release, keeping it even though currently unused
            "drop": [{"name": "Jelly", "amount": 3}, {"type": "xp", "amount": 13, "chance": 1.0}, {"type": "gold", "amount": 1, "chance": 1.0}],
            "specialAbilities": [] # used in case the enemy has a special ability, eg. the undead that can revive after a few turns.
        },
        "rare": {
            "name": "Sticky Slime",
            "health": 46,
            "maxHealth": 46,
            "phyStrength": 7,
            "magicStrength": 0,
            "phyDefense": 0,
            "magicDefense": 0,
            "dodge": 0.25, #dodge is a ratio btw, so 0.25 means 25% chance of dodging the attack
            "attacks": [{"name": "Bumpier Bump", "power": 7, "kind": "phy", "cost": {}}], #groups all of the attacks an enemy has, cost will be implemented in floor 3
            "sprite": ascii.jellyCube,
            "drop": [{"name": "Jelly", "amount": 3}, {"type": "xp", "amount": 44, "chance": 1.0}, {"type": "gold", "amount": 10, "chance": 1.0}],
            "specialAbilities": [] # used in case the enemy has a special ability, eg. the undead that can revive after a few turns.
        },
    },
    "goblin": {
        "common": {
            "name": "Mini goblin",
            "health": 10,
            "maxHealth": 10,
            "phyStrength": 6,
            "magicStrength": 4,
            "phyDefense": 3,
            "magicDefense": 1,
            "dodge": 0.05,
            "attacks": [{"name": "Spit", "power": 5, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name": "Goblin's tooth", "amount": 1.5}, {"type": "xp", "amount": 20, "chance": 1.0}, {"type": "gold", "amount": 4, "chance": 1.0}],
            "specialAbilities": []
        },
        "rare": {
            "name": "Golden goblin",
            "health": 39,
            "maxHealth": 39,
            "phyStrength": 10,
            "magicStrength": 0,
            "phyDefense": 0,
            "magicDefense": 1,
            "dodge": 0.1,
            "attacks": [{"name": "Snort", "power": 8, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name": "Goblin's tooth", "amount": 1.5}, {"type": "xp", "amount": 25, "chance": 1.0}, {"type": "gold", "amount": 50, "chance": 1.0}],
            "specialAbilities": []
        }
    },
    "skeleton": {
        "common": {
            "name": "Baby skeleton",
            "health": 10,
            "maxHealth": 10,
            "phyStrength": 5,
            "magicStrength": 6,
            "phyDefense": 1,
            "magicDefense": 3,
            "dodge": 0.05,
            "attacks": [{"name": "FUCK", "power": 5, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name": "Bone", "amount": 1.5}, {"type": "xp", "amount": 17, "chance": 1.0}, {"type": "gold", "amount": 3, "chance": 1.0}],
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
            "attacks": [{"name": "SHIT", "power": 5, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"type": "xp", "amount": 28, "chance": 1.0}, {"type": "gold", "amount": 5, "chance": 1.0}],
            "specialAbilities": []
        },
        "rare": {
            "name": "Ugly skeleton",
            "health": 22,
            "maxHealth": 22,
            "phyStrength": 15,
            "magicStrength": 0,
            "phyDefense": 7,
            "magicDefense": 7,
            "dodge": 0.05,
            "attacks": [{"name": "TFUCKSHITBD", "power": 8, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name": "Bone", "amount": 1.5}, {"type": "xp", "amount": 45, "chance": 1.0}, {"type": "gold", "amount": 11, "chance": 1.0}],
            "specialAbilities": []
        },
        "medium-rare": {
            "name": "Uglier skeleton",
            "health": 49,
            "maxHealth": 49,
            "phyStrength": 20,
            "magicStrength": 0,
            "phyDefense": 9,
            "magicDefense": 9,
            "dodge": 0.05,
            "attacks": [{"name": "TFUCKSHITBD", "power": 10, "kind": "phy", "cost": {}}],
            "sprite": None,
            "drop": [{"name": "Bone", "amount": 1.5}, {"type": "xp", "amount": 76, "chance": 1.0}, {"type": "gold", "amount": 21, "chance": 1.0}],
            "specialAbilities": []
        },
    },
    "plant": {
        "uncommon": {
            "name": "Evil Plant",
            "health": 14,
            "maxHealth": 14,
            "phyStrength": 7,
            "magicStrength": 5,
            "phyDefense": 0,
            "magicDefense": 0,
            "dodge": 0,
            "attacks": [{"name": "Devour", "power": 5, "kind": "phy", "cost": {}}],
            "sprite": ascii.jellyCube,
            "drop": [{"type": "xp", "amount": 30, "chance": 1.0}, {"type": "gold", "amount": 8, "chance": 1.0}],
            "specialAbilities": []
            },
        "u-uncommon": {
            "name": "Evil Plant",
            "health": 12,
            "maxHealth": 12,
            "phyStrength": 5,
            "magicStrength": 4,
            "phyDefense": 0,
            "magicDefense": 0,
            "dodge": 0,
            "attacks": [{"name": "Devour", "power": 5, "kind": "phy", "cost": {}}],
            "sprite": ascii.jellyCube,
            "drop": [{"type": "xp", "amount": 27, "chance": 1.0}, {"type": "gold", "amount": 6, "chance": 1.0}],
            "specialAbilities": []
            }
        },
        "zombie": {
            "common": {
                "name": "Zombie",
                "health": 9,
                "maxHealth": 9,
                "phyStrength": 3,
                "magicStrength": 1,
                "phyDefense": 0,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Death Bite", "power": 5, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"type": "xp", "amount": 15, "chance": 1.0}, {"type": "gold", "amount": 2, "chance": 1.0}],
                "specialAbilities": []
            },
            "rare": {
                "name": "Scary Zombie",
                "health": 44,
                "maxHealth": 44,
                "phyStrength": 8,
                "magicStrength": 0,
                "phyDefense": 0,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Death Bite", "power": 10, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"type": "xp", "amount": 68, "chance": 1.0}, {"type": "gold", "amount": 18, "chance": 1.0}],
                "specialAbilities": []
            },
        },
        "knight": {
            "rare": {
                "name": "Corrupted Knight",
                "health": 67, #change HP and add potion to chest so potion use is mandatory to pass
                "maxHealth": 67,
                "magicStrength": 6,
                "phyStrength": 9,
                "phyDefense": 5,
                "magicDefense": 5,
                "dodge": 0,
                "attacks": [{"name": "Crimson Slash", "power": 10, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"type": "xp", "amount": 70, "chance": 1.0}, {"type": "gold", "amount": 20, "chance": 1.0}],
                "specialAbilities": [] #if charging mega, wont be able to do other things
            },
            "epic": {
                "name": "Dark Knight",
                "health": 350,
                "maxHealth": 350,
                "phyStrength": 25,
                "magicStrength": 30,
                "phyDefense": 30,
                "magicDefense": 30,
                "dodge": 0,
                "attacks": [{"name": "Slash Inferno", "power": 30, "kind": "magic", "cost": {}},{"name": "Brutality.", "power": 35, "kind": "phy", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"name": "Dungeon Key", "amount": 1}, {"type": "xp", "amount": 176, "chance": 1.0}, {"type": "gold", "amount": 70, "chance": 1.0}],
                "specialAbilities": [] #immunte to weak attacks
            },
        },
        "shadow": {
            "legendary": {
                "name": "Shadow",
                "health": 5,
                "maxHealth": 5,
                "phyStrength": 10,
                "magicStrength": 100,
                "phyDefense": 5,
                "magicDefense": 5,
                "dodge": 0,
                "attacks": [{"name": "Rabies", "power": 50, "kind": "magic", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"type": "xp", "amount": 100, "chance": 1.0}, {"type": "gold", "amount": 40, "chance": 1.0}],
                "specialAbilities": []
            },
        },
        "witch": {
            "rare": {
                "name": "Wicked Witch",
                "health": 65,
                "maxHealth": 65,
                "phyStrength": 5,
                "magicStrength": 15,
                "phyDefense": 0,
                "magicDefense": 7,
                "dodge": 0,
                "attacks": [{"name": "Medium Flame", "power": 15, "kind": "magic", "cost": {}}],
                "sprite": ascii.jellyCube,
                "drop": [{"type": "xp", "amount": 75, "chance": 1.0}, {"type": "gold", "amount": 14, "chance": 1.0}],
                "specialAbilities": [] #todo: spawn 2 skeletons every 2 turns
            },
        },
        "bear": {
            "rare": {
                "name": "Wild bear",
                "health": 112,
                "maxHealth": 112,
                "phyStrength": 20,
                "magicStrength": 0,
                "phyDefense": 7,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Power Claw", "power": 15, "kind": "phy", "cost": {}}],
                "sprite": None,
                "drop": [{"type": "xp", "amount": 80, "chance": 1.0}, {"type": "gold", "amount": 22, "chance": 1.0}],
                "specialAbilities": [] #todo: spawn 2 skeletons every 2 turns
            },
        },
        "cloaker": {
            "rare": {
                "name": "The Cloaker",
                "health": 94,
                "maxHealth": 94,
                "phyStrength": 20,
                "magicStrength": 0,
                "phyDefense": 7,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Power Claw", "power": 15, "kind": "phy", "cost": {}}],
                "sprite": None,
                "drop": [{"type": "xp", "amount": 90, "chance": 1.0}, {"type": "gold", "amount": 25, "chance": 1.0}],
                "specialAbilities": [] 
            },
        },
        "ninja": {
            "epic": {
                "name": "Mini-Ninja",
                "health": 52,
                "maxHealth": 52,
                "phyStrength": 20,
                "magicStrength": 12,
                "phyDefense": 7,
                "magicDefense": 10,
                "dodge": 0.5,
                "attacks": [{"name": "Samurai's Criss-Cross Apple Sauce", "power": 20, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"type": "xp", "amount": 120, "chance": 1.0}, {"type": "gold", "amount": 30, "chance": 1.0}],
                "specialAbilities": [] 
            },
        },
        "pirate": {
            "epic": {
                "name": "Pirate",
                "health": 293,
                "maxHealth": 293,
                "phyStrength": 30,
                "magicStrength": 16,
                "phyDefense": 5,
                "magicDefense": 20,
                "dodge": 0.1,
                "attacks": [{"name": "Poisoned Salmon", "power": 30, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"name": "Rage Chili", "amount": 1, "chance": 1}, {"type": "xp", "amount": 160, "chance": 1.0}, {"type": "gold", "amount": 45, "chance": 1.0}],
                "specialAbilities": [] 
            },
        },
        "ghost": {
            "epic": {
                "name": "Ghosty",
                "health": 51,
                "maxHealth": 51,
                "phyStrength": 0,
                "magicStrength": 14,
                "phyDefense": 1000,
                "magicDefense": 10,
                "dodge": 0.5,
                "attacks": [{"name": "Haunt", "power": 20, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"name": "Health Potion", "amount": 1, "chance": 0.5}, {"type": "xp", "amount": 110, "chance": 1.0}, {"type": "gold", "amount": 28, "chance": 1.0}],
                "specialAbilities": [] 
            },
        },
        "undead": {
            "epic": {
                "name": "Undead",
                "health": 51,
                "maxHealth": 51,
                "phyStrength": 17,
                "magicStrength": 14,
                "phyDefense": 15,
                "magicDefense": 100,
                "dodge": 0.5,
                "attacks": [{"name": "Haunt", "power": 20, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"name": "Health Potion", "amount": 1, "chance": 0.5}, {"type": "xp", "amount": 130, "chance": 1.0}, {"type": "gold", "amount": 32, "chance": 1.0}],
                "specialAbilities": ["Revival"] #revives after 3 turns if another enemy is still standing
                
            },
        },
        "dummy": {
            "rare": {
                "name": "Dummy",
                "health": 255,
                "maxHealth": 255,
                "phyStrength": 0,
                "magicStrength": 0,
                "phyDefense": 0,
                "magicDefense": 0,
                "dodge": 0,
                "attacks": [{"name": "Abnoxious Breathing", "power": 0, "kind": "magic", "cost": {}}],
                "sprite": None,
                "drop": [{"name": "Health Potion", "amount": 1, "chance": 0.5}, {"type": "xp", "amount": 0, "chance": 1.0}, {"type": "gold", "amount": 0, "chance": 1.0}],
                "specialAbilities": ["baseImmune"] #immune to unspecial atk 
                
            },
        },
            "boss": {
            "legendary": {
                "name": "BIG THIEF AUTO",
                "health": 597,
                "maxHealth": 597,
                "phyStrength": 80,
                "magicStrength": 60,
                "phyDefense": 30,
                "magicDefense": 30,
                "dodge": 0.2,
                "attacks": [{"name": "FATALITY.", "power": 8, "kind": "phy", "cost": {}}],
                "sprite": None,
                "drop": [{"name": "Health Potion", "amount": 1, "chance": 0.5}, {"type": "xp", "amount": 300, "chance": 1.0}, {"type": "gold", "amount": 150, "chance": 1.0}],
                "specialAbilities": [] #spawn minions every 2 turns, yet to be implemented in this ver
                
            },
        },
    }

#left commented because unused in this ver

# def buildEnemy(name:str, rarity:str)->dict:
#     res:dict = {} #returns empty if no corresponding enemy found
#     if name in enemy_dict and rarity in enemy_dict[name]:
#         entry:dict = enemy_dict[name][rarity]
#         res = {
#             "name": entry["name"],
#             "health": entry["maxHealth"],
#             "maxHealth": entry["maxHealth"],
#             "phyStrength": entry["phyStrength"],
#             "magicStrength": entry["magicStrength"],
#             "phyDefense": entry["phyDefense"],
#             "magicDefense": entry["magicDefense"],
#             "dodge": entry["dodge"],
#             "attacks": entry["attacks"],
#             "sprite": entry["sprite"],
#             "drop": entry["drop"].copy(),
#             "specialAbilities": entry["specialAbilities"].copy(),
#             "lastHit": 0,
#             "lastMissed": False,
#         }
#     return res